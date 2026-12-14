# seo-intel QA core (phase 1)

The QA core makes every SEO claim carry its evidence and keeps facts apart from
guesses. It extends the source labels in `knowledge/sources.md` and never edits
the base claude-seo plugin.

| Path | What it is |
|------|------------|
| `schema/claim.schema.json` | Shape of one claim record |
| `knowledge/claims.jsonl` | Claim records (5 seed claims) |
| `scripts/claims_lint.py` | Deterministic checks, JSON output, exit 1 on errors |
| `agents/si-evidence-auditor.md` | QA agent: checks claims against sources, returns PASS / PASS WITH LABELS / FAIL |
| `skills/si/SKILL.md` | `/si` director: `qa`, `ask`, `kb` |
| `skills/si-kb/SKILL.md` | `/si-kb`: search, add, stale, lint |
| `tests/` | Linter tests and a sample draft with planted errors |
| `knowledge/sources-batch2.md` | Batch 2 source register: Kalicube, MobileMoxie, Growth Memo, Google (S8-S22, R1-R5, G5-G11) |
| `knowledge/entity-brand-serp-rules.md` | EB-01..11: Entity Home, Brand SERP, knowledge panel |
| `knowledge/mobile-entity-indexing-rules.md` | MI-01..10: mobile-first, entity-first, passages/Fraggles |
| `knowledge/ai-search-strategy-rules.md` | AI-01..14: AI Overviews, AI Mode, LLM citations |
| `knowledge/claims-batch2.jsonl` | CLM-101..120, claims for the batch 2 rules |
| `skills/si-entity-brand-check/SKILL.md` | `/si-entity-brand-check`: brand and entity audit using EB rules |

## Labels and claim types

Labels say where evidence comes from. Claim type says how strongly it may be stated.

| Label | Source | Highest claim type |
|-------|--------|--------------------|
| GOOGLE | Google docs, blog, on-record staff statements | Fact |
| SITE_DATA (new) | The user's own GSC, logs, crawl, analytics | Fact, for that site only |
| STUDY (new) | Experiments, peer-reviewed or vendor studies | Inference |
| PRACTITIONER | Expert frameworks and case studies | Inference |
| PATENT | Google patents and applications | Inference (mechanism only) |
| UNVERIFIED | Nothing checked supports it, or Google contradicts it | Assumption |

New source ID letters: `D` for site data, `R` for studies.

## Run

Batch 2 has its own register until the branches merge:

```
python3 -I seo-intel/scripts/claims_lint.py seo-intel/knowledge/claims-batch2.jsonl --sources seo-intel/knowledge/sources-batch2.md
```


```
python3 -I seo-intel/scripts/claims_lint.py seo-intel/knowledge/claims.jsonl --sources seo-intel/knowledge/sources.md
python3 -m pytest seo-intel/tests -q
```

## Not done yet

- The auditor agent has not been run end to end; only the linter is tested.
- No plugin manifest yet, so these skills and the agent are not installable as a plugin.
- `claims.jsonl` holds 5 seed claims; the SW and TM rules are not yet converted to claim records.
