---
name: si-ai-search-strategy-rules
description: AI search visibility and strategy rules (AI-xx) from Growth Memo and Kalicube, checked against Google's AI features doc.
version: 0.1 (2026-12-14, first draft)
---

# AI search and strategy rules (v0.1)

Source IDs are in `sources-batch2.md`. Wording is paraphrased. Rule IDs are stable.
Google's position (G5): AI Overviews and AI Mode use the same ranking and quality systems,
so "AEO" and "GEO" are still SEO, and no special files, chunking or AI-only writing is needed.
Read every rule below against that.

## Glossary

- **Retrieved, Cited, Trusted**: Indig's three stages of AI visibility, parallel to crawl, index,
  rank (S20).
- **Query fan-out**: the extra related queries an AI feature runs to gather results (G5).
- **Ski ramp**: Indig's finding that ChatGPT cites the top of a page most (R3).

## Rules

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| AI-01 | Report AI visibility as its own metric (citations, share of voice, impressions), next to clicks. | GOOGLE + STUDY | G5, R1, R2 | G5: Search Console now has a Generative AI performance report and impression share by query group. R1/R2: few clicks leave AI answers. |
| AI-02 | Expect fewer clicks where AI Overviews or AI Mode appear, more so on desktop and on informational queries. Plan revenue and forecasts with that in mind. | STUDY | R1, R2 | R1: desktop outbound clicks drop by about half to two-thirds with an AIO. R2: median external clicks per AI Mode task was zero; most clicks came from shopping tasks. Small US samples. |
| AI-03 | Put the main answer near the top of the page and open with a direct, definite statement. | STUDY + PRACTITIONER | R3, S20 | R3: 44% of ChatGPT citations come from the first 30% of the text. Correlation, ChatGPT only. Matches SW-02. |
| AI-04 | Use question-style headings followed straight away by the answer. | STUDY + PRACTITIONER | R3, S20 | R3: cited text has twice the question marks, mostly in headings. Matches SW-03. |
| AI-05 | Name specific entities (products, people, places, numbers) instead of generic words. | STUDY | R3 | R3: heavily cited text is far more entity-dense. Matches SW-07. |
| AI-06 | Do not split pages into "chunks" or write a separate version for AI. Good structure for people is enough. | GOOGLE | G5 | CONFLICT (soft) with how AI-03/AI-04 are often sold. Apply them as clarity rules for readers, not as AI-only rewrites. |
| AI-07 | Do not build a page for every fan-out query variation. | GOOGLE | G5 | G5 cites the scaled content abuse policy. CONFLICT with S20, which advises ranking for many long-tail and fan-out variations. Cover variations inside strong pages instead (TM-05 still applies). |
| AI-08 | Do not rely on llms.txt or other AI-only files for Google. | GOOGLE | G5 | S20 also left llms.txt out as unproven. Agreement. Other AI engines are not covered by G5. |
| AI-09 | Earn third-party mentions and presence where users double-check (Reddit, YouTube, review sites, forums). | STUDY + PRACTITIONER | R1, R2, S20, S12 | R1: about 18% opened Reddit/YouTube/another result to check. R2: comparison queries exited mostly to review sites. Same direction as EB-05. G5 warns against inauthentic mentions. |
| AI-10 | Show author credentials and proof (reviews, data, credentials) on pages that need trust. | STUDY + GOOGLE (partial) | R1, S20, G5 | R1: users first ask whether they trust the source. G5 points to the same people-first quality systems (see SW-18). |
| AI-11 | Ranking in the top 10 classically is still the main route into AI citations. | STUDY | S20 | CONTESTED 2026-12-14 by AC-01 (R11: 38% of AIO citations from the top 10 in Mar 2026; R13: ChatGPT-cited pages mostly rank 21+). S20 reports Ahrefs data: 76% of AIO citations come from top-10 pages; ~0.65 correlation with LLM mentions. Second-hand; varies by engine. Agrees with G5 (same systems). |
| AI-12 | Keep content current with real updates; do not change dates to look fresh. | GOOGLE + STUDY | S20, G5 | S20 (AirOps data): over 70% of pages ChatGPT cites were updated in the last 12 months. Correlation only. SW-17 (meaningful updates only) still governs. |
| AI-13 | Treat Search Console query data as a sample, not the full picture, especially for long-tail queries. | UNVERIFIED | R4 | R4 says ~75% of impressions are filtered; only the teaser was read. Google does document anonymised queries, but that page was not re-read this session. |
| AI-14 | Ask the main AI assistants what they say about the brand and its offers, and log gaps and errors as tasks. | PRACTITIONER | S14 | Same audit as EB-01. Answers vary run to run; record date, engine and prompt. |

## Agreement and conflict

- **Agree with Google**: AI-01, AI-08, AI-11. Indig's data and Google both say AI features sit on
  top of ordinary search, so classic SEO still feeds them.
- **Conflict**: AI-07 (fan-out pages) and AI-06 (chunking) are where popular "GEO" advice and
  Google disagree. Google's wording wins for Google surfaces; for ChatGPT/Perplexity we only have
  study data (R3), so label those findings STUDY and test them.
- **Agree with existing rules**: AI-03 = SW-02, AI-04 = SW-03, AI-05 = SW-07, AI-12 = SW-17.
  Holistic SEO and Growth Memo reach the same writing rules from different evidence.
- **Not used yet**: S21 and S22 (topic-first SEO, AI SEO strategy) are paywalled. Rules on
  strategy frameworks wait until the full text is read.
