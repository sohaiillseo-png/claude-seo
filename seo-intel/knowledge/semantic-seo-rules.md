---
name: si-semantic-seo-rules
description: Semantic content writing and topical map rules, each with source IDs and an evidence label.
version: 0.1 (2026-12-14, first draft from Holistic SEO + Google docs)
---

# Semantic SEO rules (v0.1)

Source IDs and labels are defined in `sources.md`. Wording is paraphrased.
Rule IDs are stable: skills cite them in reports (`SW-03 fail`, `TM-06 partial`).

## Glossary (practitioner terms, from S1, S3, S4, S7)

- **Source context**: the site's purpose and perspective, including how it makes money. The
  same topic is framed differently on an affiliate site than on a vendor site (S3).
- **Central entity**: the main entity a map or query template is built around (S7).
- **Core section**: pages that serve the source context directly, usually commercial (S3, S7).
- **Outer section**: supporting, mostly informational pages that link inward to the core (S7).
- **Attribute**: a property of an entity (a book's author, price, ISBN). Ranked by
  relevance to the context, prominence (how central), and popularity (search demand) (S4, S5).
- **Contextual bridge**: a link between two sub-topics through shared entities or attributes (S3).
- **Topical gap / centroid**: a missing connection between topics / a central concept other
  topics depend on (S3).
- **Query template**: a repeating query pattern with one changing slot, such as "[X] QR code
  generator" (S7).
- **Contextual vector**: the order in which headings move the reader from one sub-topic to the
  next (S7).

## A. Semantic content writing (SW)

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| SW-01 | Keep one dominant context per page. Cut opinions, analogies and tangents that pull it toward another topic. | PRACTITIONER | S4, S5 | Google G2 asks for a clear primary purpose, but at site level. |
| SW-02 | Open the page by stating its purpose and answering the main query directly. | PRACTITIONER | S1 | Not a Google statement. |
| SW-03 | Make each heading a sub-question and answer it in the first sentence under it. | PRACTITIONER + GOOGLE (partial) | S1, S2, G1 | G1 confirms passage ranking: Google judges individual sections. It does not say how headings should be phrased. |
| SW-04 | Order headings so each step leads logically to the next (broad to specific, definition before detail). | PRACTITIONER | S1, S7 | CONFLICT: G3 says heading order does not matter for Search. Treat as a clarity rule, not a ranking rule. |
| SW-05 | List the central entity's attributes and cover them in order of relevance, prominence and popularity. | PRACTITIONER | S4, S5 | Prioritisation method is the author's own. |
| SW-06 | Turn the attributes into questions (also mine autocomplete and People Also Ask) and answer them. | PRACTITIONER | S2, S4 | |
| SW-07 | Use short sentences with one fact each. Name entities explicitly; avoid pronouns that could point to two things. | PRACTITIONER | S1 | Helps extraction by AI answers too, but no Google source requires it. G1 says BERT/neural matching already parse natural language. |
| SW-08 | State verifiable facts with sources; keep personal opinion separate. | PRACTITIONER + GOOGLE | S4, G2 | G2 asks whether sources are clear and facts are free of easily checked errors. |
| SW-09 | Vary wording naturally with synonyms and related terms; never repeat keywords for their own sake. | GOOGLE + PRACTITIONER | G3, S2 | G3: keyword stuffing breaks spam policy; Google matches related wording. |
| SW-10 | Keep a snippet-target answer to about 40 words / 320 to 340 characters. | UNVERIFIED | S1, S2 | Practitioner heuristic. Google publishes no length. Test it, do not enforce it. |
| SW-11 | Put list-shaped and table-shaped facts in real HTML lists and tables. | PRACTITIONER | S2 | |
| SW-12 | On first mention, disambiguate an entity (its type or context) when the name has more than one meaning. | PRACTITIONER | S1, S4 | |
| SW-13 | Place the topic in its hierarchy: name its broader category, its sub-types and its parts (hypernym, hyponym, meronym). | PRACTITIONER | S6 | S6 body not read; rule based on its introduction and example. |
| SW-14 | Keep main content dominant; keep boilerplate (sidebars, repeated blocks) small. | PRACTITIONER | S1 | |
| SW-15 | Internal links from main content should be few and use anchors that describe the target. | GOOGLE + PRACTITIONER | G3, S1, S7 | G3 confirms descriptive anchors. The numbers in S1 ("about 3 links") and S7 ("same anchor no more than 3 times") are UNVERIFIED. |
| SW-16 | There is no target word count. Length follows the questions that need answers. | GOOGLE | G2, G3 | Overrides any per-section word counts that a brief adds. |
| SW-17 | Update content only with meaningful changes, never to look fresh. | GOOGLE + PRACTITIONER | G2, S1 | Both sources agree. |
| SW-18 | Show who wrote it, how it was made (including AI use), and why it exists. | GOOGLE | G2 | Google baseline; not from Holistic SEO. |

## B. Topical map and topical authority (TM)

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| TM-01 | Define the source context before choosing topics. It decides which topics belong and how each is framed. | PRACTITIONER + GOOGLE (partial) | S3, S7, G2 | G2 asks whether a site has a primary purpose and warns against many unrelated topics. |
| TM-02 | Choose a central entity that anchors the map and its query templates. | PRACTITIONER | S7 | "Central search intent" is part of the wider framework but no definition was found in the sources read. |
| TM-03 | Split the map into a core section (serves the source context) and an outer section (supporting); outer pages link inward to core pages. | PRACTITIONER | S3, S7 | |
| TM-04 | Expand the map three ways: more entities of the same type, more attributes of known entities, and deeper context on existing pages. | PRACTITIONER | S3 | |
| TM-05 | Find query templates (fixed pattern + changing slot), and cover both every template variation and every entity of the class ("hybrid" coverage). | PRACTITIONER + PATENT | S7, P2, P3, P4 | Patents describe query patterns and templates; they do not confirm a ranking benefit. |
| TM-06 | Give a query its own page only when demand passes a threshold and the entity or the verbs around it differ. Otherwise add a section to an existing page. | PRACTITIONER | S7, S2 | Prevents cannibalisation. Check with SERP overlap (base `seo-cluster`). |
| TM-07 | Link two topics only where they share entities or attributes (contextual bridge); close gaps between central concepts. | PRACTITIONER | S3 | S3's "at least 3 bridges per map" is UNVERIFIED. |
| TM-08 | Keep quality even inside a section; weak pages can hold back neighbours. | PRACTITIONER + GOOGLE (partial) | S1, G1 | G1 confirms site-wide signals exist, and also says they do not decide every page. |
| TM-09 | Publishing momentum (ramping frequency) builds authority. | UNVERIFIED | S1 | One author's case study. CONFLICT: G2 warns against publishing many topics hoping some rank. |
| TM-10 | Google has a confirmed "topic authority" system for news queries, using notability, original reporting and reputation. | GOOGLE | G4 | News only. Do not claim it applies to all sites. |
| TM-11 | Google has patented classifying sites into knowledge domains and expertise tiers with site vectors. | PATENT | P1 | Mechanism only. Supports the idea of site-level topical classification, not its weight. |
| TM-12 | On large sites, group similar topics in directories so Google can learn how often each section changes. | GOOGLE | G3 | G3 says this matters mainly above a few thousand URLs. Hierarchical URLs/breadcrumbs are PRACTITIONER (S2). |
| TM-13 | Research entities and questions from autocomplete, People Also Ask, Wikipedia/Wikidata, Knowledge Graph, Google Trends and competitor SERPs. | PRACTITIONER | S2, S5 | Method, not a ranking claim. |
| TM-14 | Do not enter topics where the site has no expertise just to catch traffic. | GOOGLE | G2 | |
| TM-15 | Search Console hides about 40% of query data, so use the bulk export for full query sets. | UNVERIFIED | S7 | The percentage is the author's. Check against Google's Search Console docs before using. |

## Rules dropped or held back

- "Topical authority can rank a site without backlinks" (S1): UNVERIFIED, a case-study claim.
- "Hreflang shares PageRank across language versions" (S1): UNVERIFIED, no Google source.
- Exact publishing schedules from S1 case studies: anecdote, not a rule.
