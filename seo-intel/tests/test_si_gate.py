"""Tests for seo-intel/scripts/si_gate.py and multi-file linting."""
import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gate = _load("si_gate")
claims_lint = _load("claims_lint")


@pytest.fixture
def env(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("SI_RUNS_DIR", str(tmp_path / "runs"))
    draft = tmp_path / "draft.md"
    draft.write_text("Google says it has no preferred word count.\n", encoding="utf-8")

    def call(*argv):
        code = gate.main([str(a) for a in argv])
        return code, json.loads(capsys.readouterr().out)

    code, started = call("start", "--draft", draft)
    assert code == 0
    return call, started["run_id"], draft, tmp_path


def verdict_file(tmp_path, draft, verdict="PASS", claims=None, linter="PASS", **extra):
    v = {
        "verdict": verdict,
        "draft": str(draft),
        "draft_sha256": hashlib.sha256(draft.read_bytes()).hexdigest(),
        "claims": claims if claims is not None else [
            {"claim": "CLM-001", "draft_text": "no preferred word count", "claim_type": "Fact", "labels": ["GOOGLE"], "source_check": "supported"}
        ],
        "linter": {"result": linter, "codes": []},
        **extra,
    }
    p = tmp_path / f"verdict-{verdict.replace(' ', '_')}.json"
    p.write_text(json.dumps(v), encoding="utf-8")
    return p


def test_kb_folder_lints_all_files():
    code = claims_lint.main(["--kb", str(ROOT / "knowledge"), "--today", "2026-12-14"])
    assert code == 0


def test_duplicate_ids_across_files(tmp_path, capsys):
    rec = json.dumps({"id": "CLM-001", "statement": "Google says it has no preferred word count.", "claim_type": "Fact",
                      "labels": ["GOOGLE"], "sources": [{"url": "https://developers.google.com/x", "label": "GOOGLE", "quote": "q"}],
                      "status": "verified", "review_by": "2027-06-14"})
    a, b = tmp_path / "claims-a.jsonl", tmp_path / "claims-b.jsonl"
    a.write_text(rec + "\n"); b.write_text(rec + "\n")
    assert claims_lint.main([str(a), str(b), "--today", "2026-12-14"]) == 1
    assert "E02" in capsys.readouterr().out


def test_happy_path_and_deliver(env):
    call, run, draft, tmp = env
    assert call("status", "--run", run)[1]["next_step"] == "lint"
    code, res = call("lint", "--run", run, "--kb", ROOT / "knowledge", "--today", "2026-12-14")
    assert code == 0 and res["next_step"] == "audit"
    code, res = call("deliver", "--run", run)
    assert code == 1 and res["allowed"] is False
    code, res = call("verdict", "--run", run, "--file", verdict_file(tmp, draft))
    assert code == 0 and res["next_step"] == "deliver"
    code, res = call("deliver", "--run", run)
    assert code == 0 and res["allowed"] is True
    assert call("status", "--run", run)[1]["next_step"] == "done"


def test_edit_after_verdict_blocks_delivery(env):
    call, run, draft, tmp = env
    call("lint", "--run", run, "--kb", ROOT / "knowledge", "--today", "2026-12-14")
    call("verdict", "--run", run, "--file", verdict_file(tmp, draft))
    draft.write_text("Google uses word count as a ranking factor.\n", encoding="utf-8")
    code, res = call("deliver", "--run", run)
    assert code == 1 and "changed" in res["reasons"][0]


def test_stale_hash_verdict_rejected(env):
    call, run, draft, tmp = env
    p = verdict_file(tmp, draft)
    draft.write_text("edited\n", encoding="utf-8")
    code, res = call("verdict", "--run", run, "--file", p)
    assert code == 1 and res["accepted"] is False


def test_pass_with_problem_rejected(env):
    call, run, draft, tmp = env
    claims = [{"claim": "CLM-901", "draft_text": "x", "claim_type": "Fact", "source_check": "contradicted", "problem": "patent as fact"}]
    code, res = call("verdict", "--run", run, "--file", verdict_file(tmp, draft, claims=claims))
    assert code == 1


def test_pass_with_inference_must_be_labels(env):
    call, run, draft, tmp = env
    claims = [{"claim": "CLM-002", "draft_text": "x", "claim_type": "Inference", "source_check": "n/a"}]
    assert call("verdict", "--run", run, "--file", verdict_file(tmp, draft, claims=claims))[0] == 1
    assert call("verdict", "--run", run, "--file", verdict_file(tmp, draft, "PASS WITH LABELS", claims=claims))[0] == 0


def test_needs_human_requires_question(env):
    call, run, draft, tmp = env
    assert call("verdict", "--run", run, "--file", verdict_file(tmp, draft, "NEEDS_HUMAN"))[0] == 1
    code, res = call("verdict", "--run", run, "--file", verdict_file(tmp, draft, "NEEDS_HUMAN", question="Can you share the GSC export?"))
    assert code == 0 and res["next_step"] == "ask_human"
    code, res = call("answer", "--run", run, "--text", "Attached gsc.csv")
    assert res["next_step"] == "lint"


def test_three_fails_escalate_to_human(env):
    call, run, draft, tmp = env
    call("lint", "--run", run, "--kb", ROOT / "knowledge", "--today", "2026-12-14")
    bad = [{"claim": "CLM-901", "draft_text": "x", "claim_type": "Fact", "source_check": "weaker", "problem": "overclaim"}]
    for i in range(3):
        code, res = call("verdict", "--run", run, "--file", verdict_file(tmp, draft, "FAIL", claims=bad))
        assert code == 0
    assert res["fix_rounds"] == 3 and res["next_step"] == "ask_human" and res["open_question"]


def test_reduce_is_pure():
    events = [
        {"type": "run_started", "draft": "d", "draft_sha256": "h"},
        {"type": "lint_result", "result": "PASS"},
        {"type": "qa_verdict", "verdict": "FAIL", "draft_sha256": "h"},
    ]
    assert gate.reduce(events) == gate.reduce(list(events))
    assert gate.reduce(events)["next_step"] == "fix_then_audit"


def test_bad_run_id(env):
    call, *_ = env
    code, res = call("status", "--run", "../etc")
    assert code == 2
