---
name: si-sources-batch3
description: Source register for batch 3 (Google re-read, Bing, Ahrefs, Semrush, Seer, NN/g, Screaming Frog, Oncrawl, MarketMuse, Animalz, InLinks, Clearscope, CMI).
---

# Source register, batch 3 (19 URLs sent 2026-12-14)

Same labels as `sources.md` and `QA-CORE.md`, plus the new `BING` label (IDs `B#`):
Microsoft's own Bing documentation and blog. It can support a Fact, but only for Bing,
Copilot and Bing-grounded surfaces, never for Google. IDs continue after batch 2.
All pages read 2026-12-14 unless noted. Rules paraphrase; nothing long is quoted.

Only each site's flagship original research or named method was read, not whole blogs.

## Google sources re-read (already registered)

| ID | Note |
|----|------|
| G2 | Re-read 2026-12-14 (last updated 2026-10-05). New points used: honest titles, no fabricated creators, YMYL accuracy to expert consensus, raters do not set rankings, no promised answers that do not exist. |
| G5 | Re-read 2026-12-14 (last updated 2026-12-02). New points used: Search Console setting for generative AI features, Insights query groups and impression share, social properties, Merchant Center and Business Profile, agents reading DOM and accessibility tree. |

## Bing (first-party)

| ID | Title | URL | Notes |
|----|-------|-----|-------|
| B1 | Keeping Content Discoverable with Sitemaps in AI Powered Search | https://blogs.bing.com/webmaster/July-2025/Keeping-Content-Discoverable-with-Sitemaps-in-AI-Powered-Search | 2025-07-31. lastmod with date and time; changefreq and priority ignored; sitemaps re-read at least daily; IndexNow complements sitemaps. |
| B2 | New AI Visibility Insights in Bing Webmaster Tools | https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare | 2026-06-16. AI Performance report (preview since Feb 2026): grounding queries, intents, topics, citation share, compare. Surfaces: Copilot, Bing, partner AI. |
| B3 | Elevating the Role of Grounding on the AI Web, Jordi Ribas | https://blogs.bing.com/search/February-2026/Elevating-the-Role-of-Grounding-on-the-AI-Web | 2026-02-12. Strategy post, little concrete guidance. |
| B4 | Bing Webmaster Tools product page | https://www.microsoft.com/en-us/bing/apis/bing-webmaster-tools | URL sent by Sohail. Product page only; facts taken from B1 and B2. |

## Studies

| ID | Title | URL | Notes |
|----|-------|-----|-------|
| R6 | AIO impact on Google CTR, September 2025 update (Seer Interactive) | https://www.seerinteractive.com/insights/aio-impact-on-google-ctr-september-2025-update | 3,119 informational queries, 42 clients, 25.1M organic impressions, Jun 2024-Sep 2025, GSC + Google Ads. Informational only; citation is not shown to cause CTR. |
| R7 | What it takes to rank in Google's AI Overviews in 2026 (Seer, Matt Buxbaum) | https://www.seerinteractive.com/insights/what-it-takes-to-rank-in-googles-ai-overviews-in-2026-is-not-what-you-think | 2026-05-28. 8,500 US keywords, one week (May 2026), 6,354 winning pages crawled. Snapshot, correlational. |
| R8 | Update: AI Overviews reduce clicks by 58% (Ahrefs, Ryan Law) | https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/ | 2026-02-04. 300k keywords, desktop GSC aggregate, Dec 2023 vs Dec 2025. 58% is against a forecast, not a direct before/after. |
| R9 | Brand visibility factors in ChatGPT, AI Mode and AI Overviews (Ahrefs, 75k brands + DACH sample) | https://ahrefs.com/de/blog/ai-brand-visibility-correlations/ | 2026-12-10, German edition reporting Louise Linehan's English study (2025-12-12) plus 300 DACH brands. Spearman correlations; DR > 40 brands only. |
| R10 | AI assistants prefer to cite fresher content (Ahrefs, 17M citations) | https://ahrefs.com/blog/do-ai-assistants-prefer-to-cite-fresh-content/ | 2025-07-28. Brand Radar data; ChatGPT, Perplexity, Gemini, Copilot, AIO vs organic. |
| R11 | Update: 38% of AI Overview citations pull from the top 10 (Ahrefs, Louise Linehan) | https://ahrefs.com/blog/ai-overview-citations-top-10/ | 2026-03-02. 863k SERPs, ~4M AIO URLs. Parsing changed since the 2025 study (76%), so part of the drop may be method. |
| R12 | Do higher content scores mean higher rankings? (Ahrefs, Si Quan Ong) | https://ahrefs.com/blog/seo-content-score-study/ | 2025-05-21. 20 keywords, 5 tools incl. Clearscope. Small sample; Ahrefs sells one of the tools. |
| R13 | AI search SEO traffic study (Semrush, Rachel Handley) | https://www.semrush.com/blog/ai-search-seo-traffic-study/ | 2025-07-21. 500+ marketing topics. 4.4x visitor value is modelled from conversion rates; vendor projections. |
| R14 | Semrush AI Overviews study | https://www.semrush.com/blog/semrush-ai-overviews-study/ | Mar 2025, refreshed 2025-12-15. 10M+ keywords. Some figures differ between summary and body. |
| R15 | What I learnt from analysing 7 million log file events (Screaming Frog blog, Roman Adamita) | https://www.screamingfrog.co.uk/blog/what-i-learnt-from-analysing-7-million-log-file-events/ | 2022-01-10. One e-commerce site, 10 months, Googlebot only. |
| R16 | F-shaped pattern of reading on the web (NN/g) | https://www.nngroup.com/articles/F-shaped-pattern-reading-web-content/ | 2017, reviewed 2026-08-19. Eyetracking, incl. 47-participant study; desktop and mobile. |
| R17 | How AI is changing search behaviors (NN/g) | https://www.nngroup.com/articles/ai-changing-search-behaviors/ | 2025-08-15. Qualitative, 9 participants. Direction only, no rates. |
| R18 | B2B content marketing trends research (CMI + MarketingProfs) | https://contentmarketinginstitute.com/articles/b2b-content-marketing-trends-research | 2026-11-04. Survey of 861 B2B marketers. Opinions about causes, not measurements. Not used for rules. |

## Practitioner and tool sources

| ID | Title | URL | Notes |
|----|-------|-----|-------|
| S23 | Crawl budget reserves (Oncrawl) | https://www.oncrawl.com/technical-seo/crawl-perimeter-handle-crawl-budget-reserves/ | 2026-07-28. How-to; restates Google crawl budget docs. One unexplained case figure. |
| S24 | Decoding crawl frequency (Oncrawl) | https://www.oncrawl.com/technical-seo/decoding-crawl-frequency-how-googlebot-behavior-reflects-site-health/ | 2025-06-24. Calls crawl frequency a proxy for importance; no data. |
| S25 | Semantic similarity (Screaming Frog SEO Spider docs) | https://www.screamingfrog.co.uk/seo-spider/semantic-similarity/ | Tool docs (v22+). Defaults: similarity 0.95, low relevance 0.4. |
| S26 | Personalized Difficulty and Topic Authority (MarketMuse docs) | https://docs.marketmuse.com/reference/personalized-difficulty-and-topic-authority/ | Updated 2025-01-28. Vendor metric; effort tiers are the vendor's own. |
| S27 | Content refresh strategy (Animalz, Jimmy Daly) | https://www.animalz.co/blog/content-refresh | 2020, updated 2026-05-01. Thresholds are starting points, not validated. |
| S28 | Case study: does WebPage about/mentions schema improve rankings? (InLinks) | https://inlinks.com/help/case-study-does-webpage-schema-about-mentions-improve-rankings | Test ran Apr-May 2020, ~20 sites, no control group, core update in the window. Vendor. |
| S29 | Measurable impact of entity linking (Schema App) | https://www.schemaapp.com/schema-markup/measurable-impact-of-scaling-entity-linking-for-entity-disambiguation/ | 2024-02-27. Vendor; headline numbers from single customers. Read to check S28. |
| S30 | How does Clearscope grade your content? | https://clearscope.io/support/articles/how-does-clearscope-grade-your-content | Grade = coverage of terms scraped from top results. No ranking claim. |

## Sent but nothing unique taken

| URL | Why |
|-----|-----|
| searchenginejournal.com, searchenginejournal.com/category/ai/ | News site. Its original research (Indig) is already S20, R1-R3. |
| searchengineland.com | News site. Koray's article already S7. |
| moz.com | Site blocked the fetch tool. Domain Authority basics are common knowledge; no new Moz study found. |
| copyblogger.com | Now a lead-gen agency page; no original research. |
| contentmarketinginstitute.com | Survey only (R18); no SEO rule. |
| clearscope.io | Tool page; the only testable claim (grade vs rank) is answered by R12. |

## Open verification tasks

- R9: read Linehan's English original (2025-12-12) for exact figures; R9 is a German report on it.
- R11 vs AI-11: re-check in 6 months whether the top-10 share keeps falling.
- Moz: retry moz.com in a browser for its own research (blocked here).
- Google's IndexNow position was not re-checked this session.
