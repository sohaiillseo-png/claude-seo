---
name: si
description: "Director of the seo-intel layer. Routes SEO intelligence work, records every claim with its evidence, and sends each deliverable through the si-evidence-auditor QA gate before the user sees it. Use for /si, for evidence-checked SEO answers, or to QA any SEO draft (/si qa <file>)."
user-invocable: true
argument-hint: "[qa <file> | ask <question> | kb <command>]"
metadata:
  version: "0.2.0"
  layer: seo-intel
---

# /si: seo-intel director (v0.2, QA core)

This layer sits on top of the base claude-seo plugin and never edits it. Phase 1
contains only the QA core: claim records, the linter, the QA agent and the
knowledge base. Team leads and specialists come in later phases.

## Commands

| Command | What it does |
|---|---|
| `/si qa <draft>` | Run the QA gate on an existing draft (Markdown or JSON). Optional `--claims <file>` |
| `/si ask <question>` | Answer an SEO question from the knowledge base, with labelled claims, then QA it |
| `/si kb <command>` | Hand off to the `si-kb` skill (search, add, stale, lint) |

## Files

- Claim schema: `seo-intel/schema/claim.schema.json`
- Claims: every `seo-intel/knowledge/claims*.jsonl`
- Source registers: every `seo-intel/knowledge/sources*.md` (labels GOOGLE, PATENT, PRACTITIONER, UNVERIFIED; QA core adds SITE_DATA and STUDY; batch 3 adds BING for Bing-only facts)
- Rules: `seo-intel/knowledge/semantic-seo-rules.md` (SW-xx, TM-xx)
- Linter: `python3 -I seo-intel/scripts/claims_lint.py --kb seo-intel/knowledge`
- Gate and run log: `python3 -I seo-intel/scripts/si_gate.py` (`start`, `lint`, `verdict`, `answer`, `status`, `deliver`, `list`)
- QA agent: `si-evidence-auditor`

## /si qa

The flow is driven by `si_gate.py`, not by memory. Its `status` tells you the
next step, so an interrupted run resumes from its log.

1. `si_gate.py start --draft <draft>` and keep the `run_id`. To resume, run
   `si_gate.py list` or `status --run <id>` and continue at `next_step`.
2. **Pre-fetch** (do this before the auditor, not inside it):
   `si_gate.py lint --run <id> --kb seo-intel/knowledge` (add `<claims-file>` if
   the user gave one). Then search the claims for the topics in the draft and
   keep only matching records as `claims_subset`.
3. Spawn `si-evidence-auditor` with the Agent tool. Pass `draft`, `kb`,
   `verdict_path` (next to the draft: `<draft>.qa-verdict.json`), `lint_report`
   and `claims_subset`. Do not pass your own opinion of the draft.
4. `si_gate.py verdict --run <id> --file <verdict_path>`. If it is rejected,
   send the listed problems back to the auditor once; do not edit the verdict.
5. Act on `next_step`:
   - `deliver`: run `si_gate.py deliver --run <id>`. Only if it exits 0, show
     the user the auditor's table and the deliverable.
   - `fix_then_audit`: show the FAIL table, fix the listed claims in the draft,
     then repeat from step 2 on the same run.
   - `ask_human`: ask the user the `open_question`, then log the reply with
     `si_gate.py answer --run <id> --text "<reply>"` and continue.
6. After 3 failed rounds the gate switches to `ask_human` by itself. Do not try
   a fourth fix without the user's answer.

## /si ask

1. Search `claims*.jsonl` and the `*-rules.md` files for the topic (`si-kb search`).
2. Write the answer in three blocks, in this order:
   - **What Google says** (GOOGLE Facts, each with its source)
   - **What evidence suggests** (Inferences from STUDY, PRACTITIONER, PATENT, each phrased as the auditor table requires)
   - **Open assumptions** (UNVERIFIED, each with how to test it)
3. If the knowledge base has nothing on a point, say so. Do not fill the gap
   from memory; offer to research it and add claims through `si-kb add`.
4. Save the answer to a file and any new claims to a temporary JSONL file, then
   run the `/si qa` flow on it with that file. Deliver only when
   `si_gate.py deliver` exits 0.

## Rules

- Every deliverable passes the QA gate, checked by `si_gate.py deliver`. No exceptions for "small" answers.
- The director never grades its own output.
- Never state a PATENT, PRACTITIONER, STUDY or UNVERIFIED claim as what Google does.
- When a base claude-seo rule is used (for example a word-count minimum), check
  `claims*.jsonl` for a record of it first; CLM-005 shows the pattern.
