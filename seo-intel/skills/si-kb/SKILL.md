---
name: si-kb
description: "Knowledge base for seo-intel: search, add, review and lint SEO claim records with their sources and evidence labels. Use for /si-kb or when another si skill needs to read or store a claim."
user-invocable: true
argument-hint: "[search <terms> | add | stale | lint]"
metadata:
  version: "0.1.0"
  layer: seo-intel
---

# /si-kb: claim knowledge base

Claims live in `seo-intel/knowledge/claims*.jsonl` (one file per batch), one JSON
object per line, in the shape of `seo-intel/schema/claim.schema.json`. Sources
live in `seo-intel/knowledge/sources*.md` and are cited by ID; IDs are unique
across all registers (S = practitioner,
G = Google, P = patent, D = site data, R = study).

## Commands

### search <terms>
Grep `claims*.jsonl` and the `*-rules.md` files for the terms. Show matches as a
table: id, statement, claim_type, labels, status, review_by. Mark stale rows.

### add
1. Ask for or derive: statement, scope, sources. Every source must already be in
   a `sources*.md` register; if not, add a row to the newest register first with title, URL and read date, and
   give it the next free ID for its letter.
2. Set `labels` from the sources' labels. Set `claim_type` to the highest the
   labels allow: GOOGLE, BING (Bing surfaces only) or SITE_DATA can be Fact; STUDY, PRACTITIONER, PATENT
   only Inference; UNVERIFIED only Assumption.
3. Fill `reasoning` for an Inference and `test` for an Assumption.
4. Set `review_by` to 6 months from today for GOOGLE, BING and SITE_DATA claims and
   3 months for the rest, unless the user gives a date.
5. Give the next free `CLM-` number across all claim files. Append the line to the newest batch file.
6. Run the linter. If it fails, fix the record before you finish.

### stale
Run the linter and list W01 warnings (review_by passed). For each, offer to
re-open its sources and either renew `review_by` or change `status`.

### lint
`python3 -I seo-intel/scripts/claims_lint.py --kb seo-intel/knowledge`
Show the summary line and every error. Exit code 1 means at least one error.

## Rules

- Never delete a claim. Mark it `refuted` and list what refutes it in `conflicts`.
- Never raise a claim's type without a new GOOGLE, BING or SITE_DATA source.
- Paraphrase source text in `quote` when it is long; keep it short.
