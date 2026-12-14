---
name: si
description: "Director of the seo-intel layer. Routes SEO intelligence work, records every claim with its evidence, and sends each deliverable through the si-evidence-auditor QA gate before the user sees it. Use for /si, for evidence-checked SEO answers, or to QA any SEO draft (/si qa <file>)."
user-invocable: true
argument-hint: "[qa <file> | ask <question> | kb <command>]"
metadata:
  version: "0.1.0"
  layer: seo-intel
---

# /si: seo-intel director (v0.1, QA core only)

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
- Claims: `seo-intel/knowledge/claims.jsonl`
- Source register: `seo-intel/knowledge/sources.md` (labels GOOGLE, PATENT, PRACTITIONER, UNVERIFIED; QA core adds SITE_DATA and STUDY)
- Rules: `seo-intel/knowledge/semantic-seo-rules.md` (SW-xx, TM-xx)
- Linter: `python3 -I seo-intel/scripts/claims_lint.py <claims> --sources seo-intel/knowledge/sources.md`
- QA agent: `si-evidence-auditor`

## /si qa

1. Confirm the draft path exists. If the user gave claims, use them; otherwise
   leave `claims` out and the auditor will extract them.
2. Spawn `si-evidence-auditor` with the Agent tool, passing `draft`, `claims` and
   `sources` paths. Do not pass your own opinion of the draft.
3. Show the user the auditor's verdict and table unchanged. Do not soften a FAIL.
4. Offer to fix the listed problems. After fixing, run the gate again. Only the
   auditor can change the verdict.

## /si ask

1. Search `claims.jsonl` and `semantic-seo-rules.md` for the topic (`si-kb search`).
2. Write the answer in three blocks, in this order:
   - **What Google says** (GOOGLE Facts, each with its source)
   - **What evidence suggests** (Inferences from STUDY, PRACTITIONER, PATENT, each phrased as the auditor table requires)
   - **Open assumptions** (UNVERIFIED, each with how to test it)
3. If the knowledge base has nothing on a point, say so. Do not fill the gap
   from memory; offer to research it and add claims through `si-kb add`.
4. Save any new claims to a temporary JSONL file, then run `/si qa` on the
   answer with that file. Deliver only after PASS or PASS WITH LABELS.

## Rules

- Every deliverable passes the QA gate. No exceptions for "small" answers.
- The director never grades its own output.
- Never state a PATENT, PRACTITIONER, STUDY or UNVERIFIED claim as what Google does.
- When a base claude-seo rule is used (for example a word-count minimum), check
  `claims.jsonl` for a record of it first; CLM-005 shows the pattern.
