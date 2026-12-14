# seo-intel QA core (phase 1, v0.2)

The QA core makes every SEO claim carry its evidence and keeps facts apart from
guesses. It extends the source labels in `knowledge/sources.md` and never edits
the base claude-seo plugin.

| Path | What it is |
|------|------------|
| `seo-intel/schema/claim.schema.json` | Shape of one claim record |
| `seo-intel/knowledge/claims.jsonl` | Claim records (5 seed claims) |
| `seo-intel/scripts/claims_lint.py` | Deterministic checks, JSON output, exit 1 on errors |
| `si-evidence-auditor` agent (in `seo-intel/agents/`) | QA agent: checks claims against sources, writes a JSON verdict (PASS / PASS WITH LABELS / FAIL / NEEDS_HUMAN) |
| `seo-intel/schema/qa-verdict.schema.json` | Shape of the auditor's verdict file |
| `seo-intel/scripts/si_gate.py` | Run log and delivery gate: one event log per run, resume from `status`, refuses delivery without a passing verdict on the same draft bytes, asks the user after 3 failed rounds |
| `seo-intel/skills/si/SKILL.md` | `/si` director: `qa`, `ask`, `kb` |
| `seo-intel/skills/si-kb/SKILL.md` | `/si-kb`: search, add, stale, lint |
| `seo-intel/tests/` | Linter and gate tests, and a sample draft with planted errors |
| `seo-intel/knowledge/sources-batch2.md` | Batch 2 source register: Kalicube, MobileMoxie, Growth Memo, Google (S8-S22, R1-R5, G5-G11) |
| `seo-intel/knowledge/entity-brand-serp-rules.md` | EB-01..11: Entity Home, Brand SERP, knowledge panel |
| `seo-intel/knowledge/mobile-entity-indexing-rules.md` | MI-01..10: mobile-first, entity-first, passages/Fraggles |
| `seo-intel/knowledge/ai-search-strategy-rules.md` | AI-01..14: AI Overviews, AI Mode, LLM citations |
| `seo-intel/knowledge/claims-batch2.jsonl` | CLM-101..120, claims for the batch 2 rules |
| `seo-intel/knowledge/sources-batch3.md` | Batch 3 register: Google re-read, Bing, Ahrefs, Semrush, Seer, NN/g, Screaming Frog and others (B1-B4, R6-R18, S23-S30) |
| `seo-intel/knowledge/engine-docs-rules.md` | GD-01..11 (Google docs) and BG-01..03 (Bing docs) |
| `seo-intel/knowledge/studies-ops-rules.md` | CT, AC, CR, CQ, UX rules from data studies and tested methods |
| `seo-intel/knowledge/claims-batch3.jsonl` | CLM-201 onward, claims for the batch 3 rules |
| `seo-intel/knowledge/sources-batch4.md` | Batch 4 register: papers (R19-R25), Google patents (P7-P9), Google docs (G12-G14), Bing guidelines (B5-B6) |
| `seo-intel/knowledge/papers-patents-rules.md` | RP-01..07 (papers, STUDY) and PT-01..05 (patents, mechanism only) |
| `seo-intel/knowledge/claims-batch4.jsonl` | CLM-239..258; also GD-12..17 and BG-04..05 in engine-docs-rules.md |
| `seo-intel/skills/si-entity-brand-check/SKILL.md` | `/si-entity-brand-check`: brand and entity audit using EB rules |

## Labels and claim types

Labels say where evidence comes from. Claim type says how strongly it may be stated.

| Label | Source | Highest claim type |
|-------|--------|--------------------|
| GOOGLE | Google docs, blog, on-record staff statements | Fact |
| BING (batch 3) | Microsoft's own Bing docs and blog | Fact, for Bing surfaces only |
| SITE_DATA (new) | The user's own GSC, logs, crawl, analytics | Fact, for that site only |
| STUDY (new) | Experiments, peer-reviewed or vendor studies | Inference |
| PRACTITIONER | Expert frameworks and case studies | Inference |
| PATENT | Google patents and applications | Inference (mechanism only) |
| UNVERIFIED | Nothing checked supports it, or Google contradicts it | Assumption |

New source ID letters: `D` for site data, `R` for studies, `B` for Bing.

## Run

```
python3 -I seo-intel/scripts/claims_lint.py --kb seo-intel/knowledge      # all claims*.jsonl vs all sources*.md
python3 -m pytest seo-intel/tests -q
```

QA flow for one draft (the `/si qa` skill drives these steps):

```
python3 -I seo-intel/scripts/si_gate.py start --draft report.md          # prints run_id
python3 -I seo-intel/scripts/si_gate.py lint --run <id> --kb seo-intel/knowledge
# si-evidence-auditor writes report.md.qa-verdict.json
python3 -I seo-intel/scripts/si_gate.py verdict --run <id> --file report.md.qa-verdict.json
python3 -I seo-intel/scripts/si_gate.py deliver --run <id>               # exit 0 = allowed
```

Run logs go to `$SI_RUNS_DIR`, else `$CLAUDE_PLUGIN_DATA/si-runs`, else `./si-runs`.

## 12-factor design notes

Changes C1 to C3 from the 12-factor-agents review (design doc, 2026-12-14):
one knowledge base read as a set (C1), a structured verdict with NEEDS_HUMAN (C2),
and a run log whose state is computed from events, with the gate in code (C3).

## Not done yet

- The auditor agent has not been run end to end; the linter and gate are tested.
- No plugin manifest yet, so these skills and the agent are not installable as a plugin.
- `claims.jsonl` holds 5 seed claims; the SW and TM rules are not yet converted to claim records.
