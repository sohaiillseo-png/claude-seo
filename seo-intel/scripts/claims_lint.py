#!/usr/bin/env python3
"""
claims_lint.py: deterministic checks on seo-intel claim records.

Runs before the si-evidence-auditor agent. It does not judge whether a source
really supports a claim (the agent does that); it checks that each claim is
complete and that its claim_type is not stronger than its evidence allows.

Input: a JSONL file (one claim per line) or a JSON file holding a list of claims.
Schema: seo-intel/schema/claim.schema.json

Rules (errors fail the run, warnings do not):
  E01 missing or malformed required field
  E02 duplicate claim id
  E03 Fact without a GOOGLE, BING or SITE_DATA label
  E04 UNVERIFIED label on a claim that is not an Assumption
  E05 Inference without reasoning
  E06 Assumption without a test
  E07 Fact or Inference with no sources
  E08 source id not found in sources.md (only when --sources is given)
  E09 Assumption marked verified
  E10 statement asserts what Google does ("Google uses/rewards/...", "ranking factor")
      without a GOOGLE label (warning instead when the claim is an Assumption)
  W01 review_by date has passed (stale)
  W02 conflicts listed but status is not contested or refuted
  W03 GOOGLE, BING or SITE_DATA source with no quote

Usage:
  python3 claims_lint.py claims.jsonl [more.jsonl ...] [--sources sources.md ...] [--today YYYY-MM-DD]
  python3 claims_lint.py --kb seo-intel/knowledge      # every claims*.jsonl and sources*.md there

Several claim files are checked as one set (duplicate IDs across files are E02).
Several source registers are merged before source IDs are checked.

Output: JSON on stdout. Exit code 0 when there are no errors, 1 otherwise, 2 on bad input.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

LABELS = {"GOOGLE", "BING", "PATENT", "PRACTITIONER", "UNVERIFIED", "SITE_DATA", "STUDY"}
CLAIM_TYPES = {"Fact", "Inference", "Assumption"}
STATUSES = {"verified", "contested", "unverified", "refuted"}
STRONG_LABELS = {"GOOGLE", "BING", "SITE_DATA"}
ID_RE = re.compile(r"^CLM-[0-9]{3,}$")
SOURCE_ID_RE = re.compile(r"^[SGPDRB][0-9]+$")
SOURCES_ROW_RE = re.compile(r"^\|\s*([SGPDRB][0-9]+)\s*\|", re.MULTILINE)
OVERCLAIM_RE = re.compile(
    r"\bGoogle\s+(?:uses|ranks|rewards|prefers|penali[sz]es|demotes|boosts|favou?rs)\b"
    r"|\branking\s+(?:factor|signal)\b",
    re.IGNORECASE,
)


def load_claims(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    stripped = text.lstrip()
    if stripped.startswith("["):
        data = json.loads(text)
        if not isinstance(data, list):
            raise ValueError("JSON input must be a list of claims")
        return data
    claims = []
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            claims.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ValueError(f"line {n}: {exc.msg}") from exc
    return claims


def load_source_ids(path: Path) -> set[str]:
    return set(SOURCES_ROW_RE.findall(path.read_text(encoding="utf-8")))


def parse_date(value) -> dt.date | None:
    try:
        return dt.date.fromisoformat(value)
    except (TypeError, ValueError):
        return None


def lint(claims: list[dict], source_ids: set[str] | None, today: dt.date) -> dict:
    errors: list[dict] = []
    warnings: list[dict] = []
    seen: set[str] = set()

    def err(cid, code, msg):
        errors.append({"claim": cid, "code": code, "message": msg})

    def warn(cid, code, msg):
        warnings.append({"claim": cid, "code": code, "message": msg})

    for idx, c in enumerate(claims):
        if not isinstance(c, dict):
            err(f"#{idx}", "E01", "claim is not an object")
            continue
        cid = c.get("id") if isinstance(c.get("id"), str) else f"#{idx}"

        # E01 structure
        if not ID_RE.match(str(c.get("id", ""))):
            err(cid, "E01", "id must look like CLM-001")
        if not isinstance(c.get("statement"), str) or len(c["statement"].strip()) < 10:
            err(cid, "E01", "statement missing or too short")
        ctype = c.get("claim_type")
        if ctype not in CLAIM_TYPES:
            err(cid, "E01", f"claim_type must be one of {sorted(CLAIM_TYPES)}")
        labels = c.get("labels")
        if not isinstance(labels, list) or not labels or not set(labels) <= LABELS:
            err(cid, "E01", f"labels must be a non-empty list from {sorted(LABELS)}")
            labels = [l for l in labels or [] if l in LABELS] if isinstance(labels, list) else []
        labels = set(labels)
        sources = c.get("sources")
        if not isinstance(sources, list):
            err(cid, "E01", "sources must be a list (empty only for an Assumption)")
            sources = []
        status = c.get("status")
        if status not in STATUSES:
            err(cid, "E01", f"status must be one of {sorted(STATUSES)}")
        review_by = parse_date(c.get("review_by"))
        if review_by is None:
            err(cid, "E01", "review_by must be a YYYY-MM-DD date")

        # E02 duplicates
        if cid in seen:
            err(cid, "E02", "duplicate claim id")
        seen.add(cid)

        # Strength rules
        if ctype == "Fact" and not labels & STRONG_LABELS:
            err(cid, "E03", "a Fact needs a GOOGLE, BING or SITE_DATA label; PATENT, PRACTITIONER and STUDY support Inference at most")
        if "UNVERIFIED" in labels and ctype != "Assumption":
            err(cid, "E04", "UNVERIFIED claims must be Assumptions")
        if ctype == "Inference" and not str(c.get("reasoning", "")).strip():
            err(cid, "E05", "an Inference must state its reasoning")
        if ctype == "Assumption" and not str(c.get("test", "")).strip():
            err(cid, "E06", "an Assumption must say what would confirm or refute it")
        if ctype in {"Fact", "Inference"} and not sources:
            err(cid, "E07", f"a {ctype} needs at least one source")
        if ctype == "Assumption" and status == "verified":
            err(cid, "E09", "an Assumption cannot be verified; change claim_type once evidence exists")

        statement = str(c.get("statement", ""))
        if OVERCLAIM_RE.search(statement) and "GOOGLE" not in labels:
            msg = "statement says what Google does but no GOOGLE source backs it; rephrase or add the source"
            (warn if ctype == "Assumption" else err)(cid, "E10", msg)

        # Sources
        for s in sources:
            if not isinstance(s, dict) or not (s.get("id") or s.get("url")):
                err(cid, "E01", "each source needs an id or a url")
                continue
            sid = s.get("id")
            if sid is not None and not SOURCE_ID_RE.match(str(sid)):
                err(cid, "E01", f"source id {sid!r} must look like S1, G2, B1, P3, D4 or R5")
            elif sid and source_ids is not None and sid not in source_ids:
                err(cid, "E08", f"source id {sid} is not in sources.md")
            if s.get("label") in STRONG_LABELS and not str(s.get("quote", "")).strip():
                warn(cid, "W03", f"{s.get('label')} source {sid or s.get('url')} has no quote")

        # Freshness and conflicts
        if review_by and review_by < today:
            warn(cid, "W01", f"review_by {review_by.isoformat()} has passed; re-check before reuse")
        if c.get("conflicts") and status not in {"contested", "refuted"}:
            warn(cid, "W02", "conflicts are listed, so status should be contested or refuted")

    return {
        "summary": {
            "claims": len(claims),
            "errors": len(errors),
            "warnings": len(warnings),
            "result": "FAIL" if errors else "PASS",
        },
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("claims", type=Path, nargs="*", help="JSONL or JSON list files of claim records")
    ap.add_argument("--sources", type=Path, action="append", help="source register (repeatable)")
    ap.add_argument("--kb", type=Path, help="knowledge folder: lint every claims*.jsonl against every sources*.md in it")
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD), for tests")
    args = ap.parse_args(argv)

    today = parse_date(args.today) if args.today else dt.date.today()
    if today is None:
        print(json.dumps({"error": "--today must be YYYY-MM-DD"}))
        return 2
    claim_files = list(args.claims)
    source_files = list(args.sources or [])
    if args.kb:
        claim_files += sorted(args.kb.glob("claims*.jsonl"))
        source_files += sorted(args.kb.glob("sources*.md"))
    if not claim_files:
        print(json.dumps({"error": "give claim files or --kb"}))
        return 2
    try:
        claims = []
        for f in claim_files:
            claims.extend(load_claims(f))
        source_ids = None
        if source_files:
            source_ids = set()
            for f in source_files:
                source_ids |= load_source_ids(f)
    except (OSError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}))
        return 2

    report = lint(claims, source_ids, today)
    report["inputs"] = {
        "claim_files": [str(f) for f in claim_files],
        "source_files": [str(f) for f in source_files],
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
