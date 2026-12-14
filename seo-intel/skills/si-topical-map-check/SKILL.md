---
name: si-topical-map-check
description: >
  Build or audit a topical map: source context, central entity, core vs outer
  sections, entity-attribute and query-template coverage, page-or-section
  decisions, and internal link direction. Each finding cites a rule ID and its
  evidence label. Use for "topical map", "topical authority check", "content
  gaps by entity", "core and outer section", or "query templates".
user-invocable: true
argument-hint: "<site-url | map-file> [build|audit]"
metadata:
  author: seo-intel (custom layer, draft)
  version: "0.1.0"
  status: draft
  knowledge: ../../knowledge/semantic-seo-rules.md
---

# Topical map and topical authority check (draft v0.1)

Applies section B of `knowledge/semantic-seo-rules.md`. Read it and `knowledge/sources.md`
first. The evidence rules in `si-semantic-writing` apply here too: rule ID plus label on
every finding, practitioner rules never presented as Google ranking factors.

Important framing: Google confirms a "topic authority" system only for news (TM-10) and
site-wide signals in general (G1). "Topical authority" for other sites is a practitioner
framework. Say so once at the top of every report.

## Inputs

- `audit`: a site URL. Get the URL list from the sitemap (base `seo-sitemap` or
  `scripts/sitemap_discovery.py`) or a bounded crawl (`scripts/crawl_site.py`, respects the
  base crawl limits). Titles and H1s are enough for a first pass.
- `build`: a seed (central entity + site URL or description). Optional keyword list or
  Search Console export.

## Steps

1. **Source context** (TM-01). One or two sentences: what the site does, for whom, how it
   earns. From the homepage and about page; mark `ASSUMPTION` if inferred.
2. **Central entity** (TM-02) and its type.
3. **Entity class and attributes** (TM-04, SW-05). List sibling entities of the same type
   and the attributes the site should cover. Build an entity x attribute grid.
4. **Query templates** (TM-05). From the keyword list, autocomplete and competitor titles,
   find repeating patterns with a changing slot. List each template and its variations.
5. **Classify pages** (TM-03). Mark each existing or planned page `core` or `outer`, with
   the reason.
6. **Coverage** (TM-04, TM-05). Fill the grid and template list with existing URLs. Empty
   cells are gaps. Do not invent demand numbers; mark demand `unknown` without data.
7. **Page or section** (TM-06). For each gap, recommend a new page or a section on an
   existing page. For keyword groups that may cannibalise, run the base `seo-cluster` SERP
   overlap and use it as the deciding evidence.
8. **Links** (TM-03, TM-07, SW-15). Check that outer pages link to core pages, that
   bridges connect topics sharing entities, and that anchors describe the target. Report
   orphans and links between unrelated topics.
9. **Section quality** (TM-08). Flag thin or off-context pages inside a section; hand
   page-level checks to base `seo-content` or `si-semantic-writing check`.
10. **Scope check** (TM-14). Flag clusters outside the source context.

## Output

1. One-paragraph framing (what is Google-confirmed vs practitioner).
2. Source context, central entity, templates (with `ASSUMPTION` marks).
3. Map table: `cluster | page/URL | core/outer | entity | attribute or template | status (exists/gap/merge) | link targets`.
4. Rule table: `rule | label | pass/partial/fail | evidence | fix`.
5. Prioritised actions: `GOOGLE`-backed first, then `PRACTITIONER`, then experiments for
   `UNVERIFIED` rules (with what to measure).

Save as `TOPICAL-MAP.md` in the user's working directory. No composite authority score:
coverage is reported as counts (cells filled / total) only.

## Limits

- Publishing cadence (TM-09) is an experiment, not a recommendation.
- Without search-demand data, priorities rest on relevance and source context alone; say so.
- Draft. Rules and labels change as sources are added.
