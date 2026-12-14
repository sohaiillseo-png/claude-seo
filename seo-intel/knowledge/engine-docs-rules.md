---
name: si-engine-docs-rules
description: Rules from Google's AI features and helpful content docs (re-read) and Bing's own docs (GD-xx, BG-xx).
version: 0.1 (2026-12-14)
---

# Search engine documentation rules (v0.1)

Source IDs are in `sources.md`, `sources-batch2.md` and `sources-batch3.md`. Only points not
already in SW, TM, EB, MI or AI rules are listed. GOOGLE rules hold for Google only; BING
rules hold for Bing, Copilot and Bing-grounded AI only.

## Google (GD)

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| GD-01 | Before any AI visibility work, check eligibility: the page is indexed, can show a snippet, and the site is included in the generative AI features setting in Search Console. | GOOGLE | G5 | `nosnippet` or a Search Console opt-out removes a page from AI features. Eligibility does not guarantee display. |
| GD-02 | In Search Console Insights, treat low impression share on core query groups as a trigger to review that content, and rising query groups as topic ideas. | GOOGLE | G5 | Extends AI-01 (report the metric) with what to do with it. |
| GD-03 | Add the brand's YouTube, Instagram, TikTok and X properties to Search Console and group them, to see the whole brand's AI feature performance. | GOOGLE | G5 | Fits EB-04 (same facts everywhere) and AC-02 (YouTube mentions). |
| GD-04 | For products and local businesses, keep Merchant Center feeds and the Business Profile complete; Google names them as routes into AI responses. | GOOGLE | G5 | Business Agent (brand chat on Search) is optional. |
| GD-05 | Make pages usable by AI agents: semantic HTML, a clean DOM and a correct accessibility tree. | GOOGLE | G5 | G5 says agents read screenshots, the DOM and the accessibility tree. Semantic HTML is recommended, not required. Base skill seo-agentic covers the checks. |
| GD-06 | Titles and main headings must describe the content accurately, with no exaggeration or shock wording. | GOOGLE | G2 | A self-assessment question, not a stated penalty. |
| GD-07 | Never invent creators: no AI-generated author photos, made-up names or fake credentials. | GOOGLE | G2 | G2 calls it deception. Stronger than SW-18 (show who wrote it). |
| GD-08 | On YMYL topics (health, money, safety, society), facts must match expert consensus. | GOOGLE | G2 | Rater guidance. Flag any YMYL claim that departs from consensus for expert review. |
| GD-09 | Do not publish pages that promise an answer that does not exist yet (unconfirmed release dates, rumours) or chase trends the audience does not care about. | GOOGLE | G2 | Search-engine-first warning signs. |
| GD-10 | Do not sell E-E-A-T or rater scores as ranking factors. Raters do not set rankings and E-E-A-T is not a single factor; trust matters most. | GOOGLE | G2 | Use E-E-A-T as a quality lens only. |
| GD-11 | Offer something non-commodity: first-hand experience, original data or an expert view. Generic listicles add little. | GOOGLE | G5, G2 | Agrees with AC-03 (page count does not drive AI visibility). |

## Bing (BG)

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| BG-01 | Give every sitemap URL a `lastmod` in ISO 8601 with date and time, set to the real last content change, not the sitemap build time. Skip `changefreq` and `priority`. | BING | B1 | Bing ignores changefreq and priority and re-reads sitemaps at least daily. Same spirit as SW-17 (no fake freshness). |
| BG-02 | Send IndexNow pings when URLs are added, changed or removed, alongside the sitemap. | BING | B1 | Reaches Bing and other participating engines. Google's use of IndexNow was not checked this session. |
| BG-03 | Track Copilot and Bing AI citations in Bing Webmaster Tools AI Performance: grounding queries, intents, topics, citation share and period compare. | BING | B2 | Bing says citation share is not a ranking or a scoreboard. Report it next to GD-02, not merged with it. |

## Agreement and conflict

- **Agree**: GD-11 and the studies in `studies-ops-rules.md` (AC-03) point the same way: more pages
  does not mean more AI visibility; distinct value does.
- **Agree**: GD-07 and SW-18 both require real authorship. AC-07 found no AIO gain from author
  bios; that does not weaken GD-07, which is about honesty and trust, not citations.
- **Engine split**: G5 says AI search needs no special files; Bing (B1, B2) gives concrete feeds
  and reports. Both are first-party, for different engines. Apply each to its own surface.
