---
name: si-mobile-entity-indexing-rules
description: Mobile-first indexing, entity-first indexing and passage (Fraggle) rules (MI-xx), MobileMoxie vs Google.
version: 0.1 (2026-12-14, first draft)
---

# Mobile, entity and passage indexing rules (v0.1)

Source IDs are in `sources-batch2.md`. Wording is paraphrased. Rule IDs are stable.

## Glossary (practitioner terms)

- **Entity-first indexing**: Cindy Krum's 2018 thesis that mobile-first indexing was really a
  move to organise the index around Knowledge Graph entities, not links (S16). The author calls
  the mechanism "a guess".
- **Fraggle**: fragment + handle. A result that lifts one part of a page and scrolls to it on
  click (S17, S18).

## Rules

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| MI-01 | Audit the mobile version as the version Google indexes. Mobile-first indexing is complete. | GOOGLE | G6, G7 | G7 (Oct 2023): the switch is done; sites that fail on mobile stay on the legacy desktop crawler for now. |
| MI-02 | Mobile and desktop must carry the same primary content, headings, title, meta description, alt text, robots meta and structured data. | GOOGLE | G6 | Tabs and accordions are fine. |
| MI-03 | Do not hide primary content behind a click, tap or scroll-triggered load. | GOOGLE | G6 | G6: Google won't load content that needs user interaction. |
| MI-04 | Check real mobile results per location and device, and measure pixels from top and share of screen, not only rank position. | PRACTITIONER | S19 | A measurement method. MobileMoxie sells tools for it. |
| MI-05 | Structure pages with clear headings so a single section can answer a query on its own. | GOOGLE + PRACTITIONER | G11, S17 | G11: Google ranks passages from pages; clean, well-headed pages need nothing more. Krum observed the same pattern as Fraggles. |
| MI-06 | Do not restructure an already clean page just to chase passage results. | GOOGLE | G11 | Overrides any Fraggle-hunting advice in S17. |
| MI-07 | Jump links (table of contents with anchors) may help a section get a scroll-to result. | PRACTITIONER | S17 | Krum's observation; she says links are not required. Harmless for users. |
| MI-08 | Do not claim Google organises its index by entities instead of links. Treat entity understanding as one input that Google confirms exists (Knowledge Graph), not as the index structure. | UNVERIFIED | S16, G10 | S16 is self-described speculation from 2018. No Google source checked says the index was reorganised. |
| MI-09 | Add FAQ, HowTo or Speakable markup only for rich-result eligibility that Google still offers, not to win passages. | UNVERIFIED | S17 | S17 recommends this markup. Google narrowed FAQ and dropped HowTo rich results in 2023 (to verify, see sources-batch2.md). |
| MI-10 | Make sure JavaScript-rendered content is rendered and indexed on mobile; test the rendered HTML. | PRACTITIONER + GOOGLE (partial) | S17, G6 | G6 requires equivalent content on mobile; Krum adds that JS content may be indexed later. Links to the ivfcalculators.com finding (price data only in JS). |

## Agreement and conflict

- **Agree**: MI-05. Krum's Fraggles (2019) and Google's passage ranking (2020) describe the same
  observed behaviour: parts of a page can rank on their own.
- **Conflict**: MI-06 vs S17. Google says not to optimise specially for passages; Krum gives a list
  of tactics. Keep the user-friendly ones (headings, jump links), drop the rest.
- **Speculation, not fact**: MI-08. Krum's entity-first thesis is a useful mental model but she
  labels the mechanism a guess; do not present it as how Google works.
- **Dated advice**: S16 also recommends AMP and PWAs (2018). Not carried into rules.
- **Existing rules**: MI-05 matches SW-03 (heading as sub-question, answer first). MI-02 is the
  mobile half of base claude-seo technical checks; do not duplicate it there.
