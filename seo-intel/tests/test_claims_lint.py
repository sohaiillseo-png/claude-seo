"""Tests for seo-intel/scripts/claims_lint.py."""
import copy
import datetime as dt
import importlib.util
import json
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
spec = importlib.util.spec_from_file_location("claims_lint", ROOT / "scripts" / "claims_lint.py")
claims_lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(claims_lint)

TODAY = dt.date(2026, 12, 14)
SOURCE_IDS = claims_lint.load_source_ids(HERE / "fixtures" / "sources.md")

GOOD_FACT = {
    "id": "CLM-100",
    "statement": "Google says it has no preferred word count for content.",
    "claim_type": "Fact",
    "labels": ["GOOGLE"],
    "sources": [{"id": "G2", "label": "GOOGLE", "quote": "No preferred word count."}],
    "status": "verified",
    "review_by": "2027-06-14",
}


def run(*claims, source_ids=SOURCE_IDS):
    return claims_lint.lint(list(claims), source_ids, TODAY)


def codes(report, kind="errors"):
    return sorted({e["code"] for e in report[kind]})


def variant(**changes):
    c = copy.deepcopy(GOOD_FACT)
    for k, v in changes.items():
        if v is None:
            c.pop(k, None)
        else:
            c[k] = v
    return c


def test_seed_claims_pass():
    claims = claims_lint.load_claims(ROOT / "knowledge" / "claims.jsonl")
    report = run(*claims)
    assert report["summary"]["result"] == "PASS", report


def test_good_fact_passes():
    assert run(GOOD_FACT)["summary"]["result"] == "PASS"


def test_missing_field_e01():
    assert "E01" in codes(run(variant(review_by=None)))


def test_duplicate_e02():
    assert "E02" in codes(run(GOOD_FACT, GOOD_FACT))


def test_patent_as_fact_e03():
    c = variant(labels=["PATENT"], sources=[{"id": "P1", "label": "PATENT"}], statement="A patent shows site vectors decide topical rankings.")
    assert "E03" in codes(run(c))


def test_practitioner_as_fact_e03():
    c = variant(labels=["PRACTITIONER"], sources=[{"id": "S1"}], statement="Topical maps with 300 pages always rank faster.")
    assert "E03" in codes(run(c))


def test_unverified_must_be_assumption_e04():
    c = variant(claim_type="Inference", labels=["UNVERIFIED"], reasoning="x", status="unverified")
    assert "E04" in codes(run(c))


def test_inference_needs_reasoning_e05():
    c = variant(claim_type="Inference", labels=["PRACTITIONER"], status="unverified", sources=[{"id": "S1"}])
    assert "E05" in codes(run(c))


def test_assumption_needs_test_e06():
    c = variant(claim_type="Assumption", labels=["UNVERIFIED"], sources=[], status="unverified")
    assert "E06" in codes(run(c))


def test_fact_needs_sources_e07():
    assert "E07" in codes(run(variant(sources=[])))


def test_unknown_source_id_e08():
    assert "E08" in codes(run(variant(sources=[{"id": "G99", "label": "GOOGLE", "quote": "q"}])))


def test_unknown_source_id_skipped_without_register():
    assert run(variant(sources=[{"id": "G99", "label": "GOOGLE", "quote": "q"}]), source_ids=None)["summary"]["result"] == "PASS"


def test_assumption_cannot_be_verified_e09():
    c = variant(claim_type="Assumption", labels=["UNVERIFIED"], sources=[], test="t", status="verified")
    assert "E09" in codes(run(c))


def test_overclaim_without_google_e10():
    c = variant(
        claim_type="Inference",
        labels=["PATENT"],
        sources=[{"id": "P1"}],
        reasoning="patent",
        status="unverified",
        statement="Google uses website representation vectors to rank sites.",
    )
    assert "E10" in codes(run(c))


def test_overclaim_on_assumption_is_warning():
    c = variant(
        claim_type="Assumption",
        labels=["UNVERIFIED"],
        sources=[],
        test="t",
        status="unverified",
        statement="Dwell time is a ranking factor.",
    )
    r = run(c)
    assert r["summary"]["result"] == "PASS"
    assert "E10" in codes(r, "warnings")


def test_stale_w01():
    assert "W01" in codes(run(variant(review_by="2026-01-01")), "warnings")


def test_conflict_status_w02():
    assert "W02" in codes(run(variant(conflicts=["CLM-005"])), "warnings")


def test_google_source_without_quote_w03():
    assert "W03" in codes(run(variant(sources=[{"id": "G2", "label": "GOOGLE"}])), "warnings")


def test_cli_exit_codes(tmp_path, capsys):
    good = tmp_path / "good.jsonl"
    good.write_text(json.dumps(GOOD_FACT) + "\n", encoding="utf-8")
    assert claims_lint.main([str(good), "--today", "2026-12-14"]) == 0
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps([variant(sources=[])]), encoding="utf-8")
    assert claims_lint.main([str(bad), "--today", "2026-12-14"]) == 1
    broken = tmp_path / "broken.jsonl"
    broken.write_text("{not json\n", encoding="utf-8")
    assert claims_lint.main([str(broken)]) == 2
    capsys.readouterr()


def test_sample_draft_planted_errors_caught():
    claims = claims_lint.load_claims(HERE / "fixtures" / "sample-draft-claims.jsonl")
    report = run(*claims)
    found = {(e["claim"], e["code"]) for e in report["errors"]}
    assert ("CLM-001", "E03") not in found
    assert {("CLM-901", "E03"), ("CLM-901", "E10"), ("CLM-902", "E04")} <= found


def test_bing_fact_passes_with_b_source():
    c = variant(labels=["BING"], sources=[{"id": "B1", "label": "BING", "quote": "Bing ignores changefreq."}])
    assert run(c, source_ids={"B1"})["summary"]["result"] == "PASS"


def test_bing_source_must_be_registered():
    c = variant(labels=["BING"], sources=[{"id": "B9", "label": "BING", "quote": "q"}])
    assert "E08" in codes(run(c, source_ids={"B1"}))


def test_kb_passes():
    claims = []
    for f in sorted((ROOT / "knowledge").glob("claims*.jsonl")):
        claims += claims_lint.load_claims(f)
    ids = set()
    for f in sorted((ROOT / "knowledge").glob("sources*.md")):
        ids |= claims_lint.load_source_ids(f)
    report = run(*claims, source_ids=ids)
    assert report["summary"]["result"] == "PASS", report["errors"]
