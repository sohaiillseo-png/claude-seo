---
name: si-sources
description: Source register for the seo-intel knowledge files. Every rule cites an ID from here.
---

# Source register

Each rule in `semantic-seo-rules.md` cites one or more IDs below. Read dates are when
Claude fetched the page. Summaries in the rules are paraphrased, never copied.

## Evidence labels

| Label | Meaning | How to use it |
|-------|---------|---------------|
| `GOOGLE` | Google says it in its own documentation or blog. | Can be stated as Google guidance. |
| `PATENT` | A Google patent or application describes a mechanism. | Possible mechanism only. A patent does not prove Google uses it. |
| `PRACTITIONER` | Holistic SEO / Koray Tuğberk Gübür method, backed by the author's own case studies. | Present as "a practitioner framework recommends". Never as a Google fact. |
| `UNVERIFIED` | A specific number or claim no checked source supports, or one a Google source contradicts. | Use as a hypothesis to test, or drop. |

A rule can carry two labels (for example `PRACTITIONER` + partial `GOOGLE` support). A
`CONFLICT` note marks rules where a Google source disagrees with the practitioner claim.

## Practitioner sources (Holistic SEO, author Koray Tuğberk Gübür)

| ID | Title | URL | Notes |
|----|-------|-----|-------|
| S1 | Topical Authority (case study + concepts) | https://www.holisticseo.digital/theoretical-seo/topical-authority/ | Read 2026-12-14. Long case study; figures are self-reported. |
| S2 | Semantic SEO | https://www.holisticseo.digital/theoretical-seo/semantic/ | Read 2026-12-14. Introductory; part of it is in Turkish. |
| S3 | How to Expand a Topical Map for Higher Topical Authority | https://www.holisticseo.digital/seo-research-study/topical-map | Published 2023-01-05. Read 2026-12-14. |
| S4 | Importance of Entity-oriented Search Understanding for SEO | https://www.holisticseo.digital/?p=13732 | Published 2022-11-08, modified 2023-04-16. |
| S5 | Entity SEO | https://www.holisticseo.digital/seo-research-study/entity-seo | Read 2026-12-14. |
| S6 | Lexical Semantics | https://www.holisticseo.digital/seo-research-study/lexical-semantics | Only the introduction was readable; body not seen. |
| S7 | Query templates: Expanding the scope of topical authority (Search Engine Land) | https://searchengineland.com/query-templates-topical-authority-484676 | Same author, 2026-08-12. Most explicit on core/outer sections and central entity. |

## Google sources

| ID | Title | URL | Notes |
|----|-------|-----|-------|
| G1 | A guide to Google Search ranking systems | https://developers.google.com/search/docs/appearance/ranking-systems-guide | Last updated 2026-12-01. |
| G2 | Creating helpful, reliable, people-first content | https://developers.google.com/search/docs/fundamentals/creating-helpful-content | Last updated 2026-10-05. |
| G3 | SEO Starter Guide | https://developers.google.com/search/docs/fundamentals/seo-starter-guide | Last updated 2026-12-01. |
| G4 | Understanding news topic authority (Google Search Central blog) | https://developers.google.com/search/blog/2023/05/understanding-news-topic-authority | May 2023. Body read via Search Engine Land coverage: https://searchengineland.com/google-launches-new-topic-authority-system-to-better-surface-news-content-427485 |

## Patents (mechanism only, not confirmed in use)

| ID | Title | Number / URL | Notes |
|----|-------|--------------|-------|
| P1 | Website Representation Vector to Generate Search Results and Classify Website | WO2020033805 (filed 2018-08-10) | Summary via Bill Slawski: https://gofishdigital.com/blog/website-representation-vectors/ . Cited by S1. |
| P2 | Determining user intent from query patterns | https://patents.google.com/patent/US8868548B2/en | Cited by S7. Patent page not opened yet. |
| P3 | Query suggestion templates | https://patents.google.com/patent/US10635717B2/en | Cited by S7. Not opened yet. |
| P4 | Automatic query pattern generation | https://patents.google.com/patent/US10467256B2/en | Cited by S7. Not opened yet. |
| P5 | Anchor tag indexing | https://patents.google.com/patent/US10210256B2/en | Cited by S7. Not opened yet. |
| P6 | Generating query answers | https://patents.google.com/patent/US10031953B2/en | Cited by S7. Not opened yet. |

## Open verification tasks

- Open P2 to P6 on patents.google.com and confirm titles and claims match how S7 uses them.
- S1, S3 and S6 were cut off by the fetch tool at about 100k characters; read the rest in a browser.
- Terms used in the wider Koray framework but not found in the pages read: "central search
  intent", "macro/micro context" definitions, "contextual flow", root/rare/unique attributes.
  Rules that use them are marked as needing a source.
