#!/usr/bin/env python3
"""
si_gate.py: run log and delivery gate for the seo-intel QA flow.

Every /si run is a list of events in one JSONL file (12-factor: one state,
resumable, readable). The current state is always computed from the events,
never stored separately. Delivery is refused in code unless the latest QA
verdict passes AND was made on the exact draft bytes being delivered.

Subcommands (all print JSON):
  start   --draft FILE [--kind qa|ask]     new run; prints run_id
  lint    --run ID [--kb DIR] [claims...]  run claims_lint.py, log the result
  verdict --run ID --file qa-verdict.json  validate and log an auditor verdict
  answer  --run ID --text "..."            log the user's answer to NEEDS_HUMAN
  status  --run ID                         state and the next step (use to resume)
  deliver --run ID                         exit 0 only if delivery is allowed
  list                                     runs in the run folder

Run folder: $SI_RUNS_DIR, else $CLAUDE_PLUGIN_DATA/si-runs, else ./si-runs.
Exit codes: 0 ok, 1 refused (gate closed or invalid verdict), 2 bad input.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import os
import sys
import uuid
from pathlib import Path

MAX_FIX_ROUNDS = 3
VERDICTS = {"PASS", "PASS WITH LABELS", "FAIL", "NEEDS_HUMAN"}
PASSING = {"PASS", "PASS WITH LABELS"}
BAD_CHECKS = {"weaker", "not found", "contradicted"}
SOURCE_CHECKS = BAD_CHECKS | {"supported", "not checked", "n/a"}
CLAIM_TYPES = {"Fact", "Inference", "Assumption"}
HERE = Path(os.path.dirname(os.path.abspath(__file__)))


def runs_dir() -> Path:
    if os.environ.get("SI_RUNS_DIR"):
        return Path(os.environ["SI_RUNS_DIR"])
    if os.environ.get("CLAUDE_PLUGIN_DATA"):
        return Path(os.environ["CLAUDE_PLUGIN_DATA"]) / "si-runs"
    return Path("si-runs")


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def log_path(run_id: str) -> Path:
    if not run_id or any(c in run_id for c in "/\\.") :
        raise ValueError("bad run id")
    return runs_dir() / f"{run_id}.jsonl"


def read_events(run_id: str) -> list[dict]:
    p = log_path(run_id)
    if not p.exists():
        raise ValueError(f"no run {run_id}")
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def append(run_id: str, event: dict) -> dict:
    event = {"at": now(), **event}
    with log_path(run_id).open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(event, ensure_ascii=False) + "\n")
    return event


def reduce(events: list[dict]) -> dict:
    """Pure function: events -> state and next step."""
    state = {
        "draft": None,
        "draft_sha256": None,
        "lint": None,
        "last_verdict": None,
        "verdict_sha256": None,
        "fix_rounds": 0,
        "open_question": None,
        "delivered": False,
    }
    for e in events:
        t = e.get("type")
        if t == "run_started":
            state.update(draft=e["draft"], draft_sha256=e["draft_sha256"], kind=e.get("kind"))
        elif t == "lint_result":
            state["lint"] = e["result"]
        elif t == "qa_verdict":
            state["last_verdict"] = e["verdict"]
            state["verdict_sha256"] = e["draft_sha256"]
            if e["verdict"] == "FAIL":
                state["fix_rounds"] += 1
            state["open_question"] = e.get("question") if e["verdict"] == "NEEDS_HUMAN" else None
        elif t == "human_answer":
            state["open_question"] = None
            state["fix_rounds"] = 0
        elif t == "delivered":
            state["delivered"] = True

    v = state["last_verdict"]
    if state["delivered"]:
        nxt = "done"
    elif state["open_question"]:
        nxt = "ask_human"
    elif state["fix_rounds"] >= MAX_FIX_ROUNDS and v == "FAIL":
        nxt = "ask_human"
        state["open_question"] = f"QA failed {state['fix_rounds']} times. Fix the listed claims yourself, drop them, or accept them as labelled assumptions?"
    elif state["lint"] is None:
        nxt = "lint"
    elif v is None:
        nxt = "audit"
    elif v == "FAIL":
        nxt = "fix_then_audit"
    elif v in PASSING:
        nxt = "deliver"
    else:
        nxt = "audit"
    state["next_step"] = nxt
    return state


def validate_verdict(v: dict, draft: Path) -> list[str]:
    problems = []
    if not isinstance(v, dict):
        return ["verdict file must hold a JSON object"]
    verdict = v.get("verdict")
    if verdict not in VERDICTS:
        problems.append(f"verdict must be one of {sorted(VERDICTS)}")
    if v.get("draft_sha256") != sha256(draft):
        problems.append("draft_sha256 does not match the draft as it is now; re-run the audit on this version")
    claims = v.get("claims")
    if not isinstance(claims, list):
        problems.append("claims must be a list")
        claims = []
    linter = v.get("linter") or {}
    if linter.get("result") not in {"PASS", "FAIL"}:
        problems.append("linter.result must be PASS or FAIL")
    for i, c in enumerate(claims):
        if not isinstance(c, dict):
            problems.append(f"claims[{i}] must be an object")
            continue
        if c.get("claim_type") not in CLAIM_TYPES:
            problems.append(f"claims[{i}].claim_type invalid")
        if c.get("source_check") not in SOURCE_CHECKS:
            problems.append(f"claims[{i}].source_check invalid")
    bad = [c for c in claims if isinstance(c, dict) and (c.get("problem") or c.get("source_check") in BAD_CHECKS)]
    if verdict in PASSING:
        if linter.get("result") != "PASS":
            problems.append(f"{verdict} is not allowed while the linter fails")
        if bad:
            problems.append(f"{verdict} is not allowed with {len(bad)} claim(s) that list a problem or a failed source check")
        unrec_facts = [c for c in claims if isinstance(c, dict) and c.get("claim") == "unrecorded" and c.get("claim_type") == "Fact"]
        if unrec_facts:
            problems.append("an unrecorded claim stated as Fact cannot pass")
    if verdict == "PASS" and any(isinstance(c, dict) and c.get("claim_type") != "Fact" for c in claims):
        problems.append("PASS means every claim is a Fact; use PASS WITH LABELS")
    if verdict == "FAIL" and not bad and linter.get("result") != "FAIL":
        problems.append("FAIL must name at least one claim problem or a linter failure")
    if verdict == "NEEDS_HUMAN" and not str(v.get("question", "")).strip():
        problems.append("NEEDS_HUMAN needs one question for the user")
    return problems


def load_lint():
    spec = importlib.util.spec_from_file_location("claims_lint", HERE / "claims_lint.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def out(obj: dict, code: int = 0) -> int:
    print(json.dumps(obj, indent=2, ensure_ascii=False))
    return code


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="seo-intel run log and delivery gate")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("start"); s.add_argument("--draft", type=Path, required=True); s.add_argument("--kind", default="qa")
    s = sub.add_parser("lint"); s.add_argument("--run", required=True); s.add_argument("--kb", type=Path); s.add_argument("claims", nargs="*", type=Path)
    s.add_argument("--sources", type=Path, action="append"); s.add_argument("--today")
    s = sub.add_parser("verdict"); s.add_argument("--run", required=True); s.add_argument("--file", type=Path, required=True)
    s = sub.add_parser("answer"); s.add_argument("--run", required=True); s.add_argument("--text", required=True)
    s = sub.add_parser("status"); s.add_argument("--run", required=True)
    s = sub.add_parser("deliver"); s.add_argument("--run", required=True)
    sub.add_parser("list")
    args = ap.parse_args(argv)

    try:
        if args.cmd == "start":
            if not args.draft.is_file():
                return out({"error": f"draft not found: {args.draft}"}, 2)
            runs_dir().mkdir(parents=True, exist_ok=True)
            run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:6]
            append(run_id, {"type": "run_started", "kind": args.kind, "draft": str(args.draft.resolve()), "draft_sha256": sha256(args.draft)})
            return out({"run_id": run_id, "log": str(log_path(run_id)), **reduce(read_events(run_id))})

        if args.cmd == "list":
            d = runs_dir()
            runs = []
            for p in sorted(d.glob("*.jsonl")) if d.exists() else []:
                st = reduce(read_events(p.stem))
                runs.append({"run_id": p.stem, "draft": st["draft"], "next_step": st["next_step"], "last_verdict": st["last_verdict"]})
            return out({"runs": runs})

        events = read_events(args.run)
        state = reduce(events)

        if args.cmd == "status":
            return out({"run_id": args.run, **state})

        if args.cmd == "lint":
            mod = load_lint()
            files = list(args.claims)
            srcs = list(args.sources or [])
            if args.kb:
                files += sorted(args.kb.glob("claims*.jsonl"))
                srcs += sorted(args.kb.glob("sources*.md"))
            if not files:
                return out({"error": "give claim files or --kb"}, 2)
            claims = [c for f in files for c in mod.load_claims(f)]
            ids = set().union(*(mod.load_source_ids(f) for f in srcs)) if srcs else None
            today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
            report = mod.lint(claims, ids, today)
            append(args.run, {"type": "lint_result", "result": report["summary"]["result"],
                              "codes": sorted({e["code"] for e in report["errors"]}), "summary": report["summary"]})
            return out({"run_id": args.run, "lint": report, **reduce(read_events(args.run))})

        if args.cmd == "verdict":
            draft = Path(state["draft"])
            try:
                v = json.loads(args.file.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                return out({"error": f"cannot read verdict: {exc}"}, 2)
            problems = validate_verdict(v, draft)
            if problems:
                append(args.run, {"type": "verdict_rejected", "problems": problems})
                return out({"run_id": args.run, "accepted": False, "problems": problems}, 1)
            append(args.run, {"type": "qa_verdict", "verdict": v["verdict"], "draft_sha256": v["draft_sha256"],
                              "question": v.get("question"), "claims": len(v["claims"]),
                              "problems": [c.get("claim") for c in v["claims"] if c.get("problem")]})
            return out({"run_id": args.run, "accepted": True, **reduce(read_events(args.run))})

        if args.cmd == "answer":
            append(args.run, {"type": "human_answer", "text": args.text})
            return out({"run_id": args.run, **reduce(read_events(args.run))})

        if args.cmd == "deliver":
            draft = Path(state["draft"])
            reasons = []
            if state["last_verdict"] not in PASSING:
                reasons.append(f"latest QA verdict is {state['last_verdict'] or 'missing'}")
            if not draft.is_file():
                reasons.append("draft file is missing")
            elif state["verdict_sha256"] != sha256(draft):
                reasons.append("draft changed after the QA verdict; audit this version")
            if reasons:
                append(args.run, {"type": "delivery_refused", "reasons": reasons})
                return out({"run_id": args.run, "allowed": False, "reasons": reasons}, 1)
            append(args.run, {"type": "delivered", "verdict": state["last_verdict"]})
            return out({"run_id": args.run, "allowed": True, "verdict": state["last_verdict"]})
    except ValueError as exc:
        return out({"error": str(exc)}, 2)
    return out({"error": "unknown command"}, 2)


if __name__ == "__main__":
    sys.exit(main())
