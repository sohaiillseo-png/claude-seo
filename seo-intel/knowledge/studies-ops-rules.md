---
name: si-studies-ops-rules
description: Rules from original data studies and tested methods (CT clicks, AC AI citations, CR crawl, CQ content ops, UX reading).
version: 0.1 (2026-12-14)
---

# Data studies and operating methods (v0.1)

Source IDs are in `sources-batch3.md` (and earlier registers). STUDY rules are correlations
from vendors or researchers unless the note says otherwise: state them as "a study found",
never as what Google does. Numbers carry their study and date.

## Clicks and traffic (CT)

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| CT-01 | Track, per query, whether the site is cited in the AI Overview. Cited queries kept more clicks in one study: about 35% higher organic CTR and 91% higher paid CTR than uncited ones. | STUDY | R6 | Informational queries only. Authors say brand strength may cause both. |
| CT-02 | Forecast AIO click loss as a range, not one number: roughly 50% to 65% fewer clicks at position 1 across studies. | STUDY | R6, R8, R1 | R8: 58% vs a forecast (desktop, Dec 2025). R6: -49% (cited) to -65% (not cited), year on year. Refines AI-02. |
| CT-03 | Before blaming AI Overviews for a CTR drop, compare with a control set of the site's queries that show no AIO. | STUDY | R6, R8 | Non-AIO CTR also fell (R6: about 41% over 15 months), so part of any drop is not AIO. Also check CQ-04 before calling it decay. |
| CT-04 | Re-check which keywords trigger an AIO every month. Coverage swings and now reaches commercial, transactional and navigational queries. | STUDY | R14 | Semrush: 6.5% of queries (Jan 2025), 24.6% (Jul), 15.7% (Nov). |
| CT-05 | Measure AI referral conversion in the site's own analytics before using vendor multipliers in a business case. | STUDY | R13 | Semrush's 4.4x visitor value is modelled from conversion rates, not measured per site. |

## AI citations (AC)

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| AC-01 | Do not promise that a top-10 ranking brings an AI citation. Newer data shows most citations come from outside the top 10. | STUDY | R11, R13 | CONFLICT with AI-11 / CLM-117. R11 (Mar 2026): 38% of AIO citations from the top 10, down from 76% in 2025 (method changed too). R13: ChatGPT-cited pages ranked 21+ about 90% of the time. Ranking still helps; it is no longer "most". |
| AC-02 | Grow brand mentions on the web and on YouTube; these track AI brand visibility far more closely than backlinks or Domain Rating. | STUDY | R9 | English 75k-brand study: YouTube mentions ~0.74, web mentions 0.66-0.71, DR ~0.27-0.33, backlinks ~0.19-0.24. Germany: branded search volume strongest (0.73-0.79). Market matters. Agrees with AI-09, EB-05. |
| AC-03 | Do not scale page count to win AI visibility. | STUDY + GOOGLE | R9, G5 | Page count ~0.19 in the English study (near none). In Germany it was 0.53-0.56 for AIO and AI Mode, so test per market. G5 warns about scaled content abuse. |
| AC-04 | Spend freshness effort on ChatGPT and Perplexity visibility first; Google AIO showed no freshness preference. | STUDY | R10 | 17M citations: assistants cited content ~26% newer than organic results; ChatGPT most. AIO cited slightly older content. Refines AI-12; SW-17 still bans fake updates. |
| AC-05 | Monitor Reddit and Quora threads on core topics and take part honestly; they hold a large share of AIO citations. | STUDY + GOOGLE | R7, R13, G5 | R7: Reddit took ~20% of first-citation slots (May 2026). R13: Quora and Reddit are the top two AIO domains. G5: inauthentic mentions do not help. |
| AC-06 | Do not add FAQ or HowTo markup to win AI citations. | STUDY + GOOGLE | R7, G5 | R7: pages with the most FAQ/HowTo schema did far worse (about 10x). G5: no special AI schema. Agrees with MI-09. |
| AC-07 | Do not sell author bios as an AI Overview citation lever. Keep them for readers and trust. | STUDY | R7 | R7 found the most author-bio-heavy cohort had the lowest AIO share. CONFLICT (soft) with AI-10. GD-07 and SW-18 still apply. |
| AC-08 | For definition queries, answer short (under ~250 words) or give a focused 1k-2k word page; very long guides rarely win the citation. | STUDY | R7 | One-week US snapshot. Agrees with SW-16: no target word count. |

## Crawl and logs (CR)

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| CR-01 | Expect Googlebot to keep crawling old 301s and 404s for months or years; on its own that is not an error to fix. | STUDY | R15 | One site, 10 months, 7.2M Googlebot events. |
| CR-02 | Do not read crawl frequency as page value. Check value with clicks and conversions. | STUDY | R15, S24 | CONFLICT: S24 calls crawl frequency a proxy for importance with no data; R15 found crawls did not track clicks except on the home page, and slow pages were crawled heavily. |
| CR-03 | Check that server IPs and alternate hosts do not serve indexable copies of the site. | STUDY | R15 | The studied site had 8 indexable IPs. Canonicals or redirects to the main host fix it. |

## Content operations (CQ)

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| CQ-01 | Use content-score tools as a coverage checklist only, never as a target to hit. | STUDY | R12, S30 | R12: weak correlation with rankings for all five tools, Clearscope among the weakest. 20 keywords. Agrees with SW-09, SW-16. |
| CQ-02 | Find overlap and off-topic pages with embeddings: strip boilerplate, flag pairs above ~0.95 similarity and pages far from the site centroid (below ~0.4), then review by hand. | PRACTITIONER | S25 | Screaming Frog defaults, not tested thresholds. Supports TM-01 (source context) and TM-08 (even quality). |
| CQ-03 | Rank topic opportunities by difficulty for this site: generic difficulty minus the site's existing authority on the topic. | PRACTITIONER | S26 | MarketMuse "Personalized Difficulty". Effort tiers are vendor's own. Agrees with TM-14 and TM-01. |
| CQ-04 | Flag a page for refresh when two or more decay signals hit: traffic down >20% in 90 days, a >5 position loss, CTR falling while impressions hold, AI citations falling, or no new referring domains in 6 months. Refresh pages with links and rankings, consolidate overlaps, prune the rest. | PRACTITIONER | S27 | Animalz thresholds are starting points. Check CT-03 first: falling CTR with steady impressions may be an AIO, not decay. |
| CQ-05 | Treat `about` and `mentions` entity schema as an untested idea, not a ranking tactic. | UNVERIFIED | S28, S29, G5 | S28: ~20 sites, no control, core update mid-test. S29: single-customer results. G5: no special schema for AI. |

## Reading behaviour (UX)

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| UX-01 | Put the most important point in the first two paragraphs and the most informative words at the start of each heading. | STUDY | R16 | Eyetracking: people scan in an F shape on unformatted text. Agrees with SW-02, AI-03. |
| UX-02 | Format for scanning: prominent headings, bold key terms, lists, and link text that says where it goes. | STUDY | R16 | "Layer-cake" scanning of headings is the efficient pattern. Agrees with SW-11, SW-15. |
| UX-03 | Expect quick-fact queries to end in the AI answer; aim pages at deeper research and at the moment users check an AI answer. | STUDY | R17, R1 | NN/g (9 people): AIO for quick facts, AI chat for synthesis, classic search to verify. Direction only. |

## Agreement and conflict

- **Main conflict**: AC-01 vs AI-11 (CLM-117). The 2025 "76% from top 10" figure is out of date;
  CLM-117 is now `contested`. Google (G5) still says AI features run on core ranking systems, so
  ranking helps, but fan-out queries pull citations from outside the original top 10.
- **Soft conflicts**: AC-07 vs AI-10 (author proof); CR-02 vs S24 (crawl frequency).
- **Market split**: AC-02/AC-03 numbers differ between English and German data. Do not apply one
  market's ranking of factors to another.
- **Agree with Google**: AC-03, AC-05, AC-06 match G5. CQ-01 and AC-08 match SW-16.
