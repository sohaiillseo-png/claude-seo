# seo-intel (custom layer, draft)

Custom skills and knowledge files built on top of Claude SEO. Nothing in this folder
edits the base plugin. All names use the `si-` prefix so they never collide with
base `seo-*` skills.

| Path | What it is |
|------|------------|
| `seo-intel/knowledge/sources.md` | Source register and the four evidence labels (GOOGLE, PATENT, PRACTITIONER, UNVERIFIED) |
| `seo-intel/knowledge/semantic-seo-rules.md` | Semantic writing (SW-xx) and topical map (TM-xx) rules, each sourced and labelled |
| `seo-intel/skills/si-semantic-writing/` | Draft skill: semantic brief, write, and check |
| `seo-intel/skills/si-topical-map-check/` | Draft skill: build or audit a topical map |
| `QA-CORE.md` | QA core: claim records, linter, evidence auditor, run log and delivery gate, `/si` and `/si-kb` |

Status: v0.1 draft, not installed. First sources: Holistic SEO (Koray Tuğberk Gübür) and
Google Search Central docs. New sources are added to a `sources*.md` register and cited by ID; IDs are unique across registers.

To try a skill locally before packaging: copy its folder into `~/.claude/skills/` together
with the `knowledge/` folder at `~/.claude/skills/si-knowledge/`, and update the
`knowledge:` path in the skill's front matter.
