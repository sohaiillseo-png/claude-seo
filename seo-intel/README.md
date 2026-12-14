# seo-intel (custom layer, draft)

Custom skills and knowledge files built on top of Claude SEO. Nothing in this folder
edits the base plugin. All names use the `si-` prefix so they never collide with
base `seo-*` skills.

| Path | What it is |
|------|------------|
| `knowledge/sources.md` | Source register and the four evidence labels (GOOGLE, PATENT, PRACTITIONER, UNVERIFIED) |
| `knowledge/semantic-seo-rules.md` | Semantic writing (SW-xx) and topical map (TM-xx) rules, each sourced and labelled |
| `skills/si-semantic-writing/` | Draft skill: semantic brief, write, and check |
| `skills/si-topical-map-check/` | Draft skill: build or audit a topical map |

Status: v0.1 draft, not installed. First sources: Holistic SEO (Koray Tuğberk Gübür) and
Google Search Central docs. New sources are added to `sources.md` and cited by ID.

To try a skill locally before packaging: copy its folder into `~/.claude/skills/` together
with the `knowledge/` folder at `~/.claude/skills/si-knowledge/`, and update the
`knowledge:` path in the skill's front matter.
