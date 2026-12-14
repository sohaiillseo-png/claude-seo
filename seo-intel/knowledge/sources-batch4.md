---
name: si-sources-batch4
description: Source register for batch 4 (research papers, Google patents, Google docs re-read, Bing guidelines).
---

# Source register, batch 4 (12 URLs sent 2026-12-14)

Same labels as earlier registers. Papers are `STUDY`: they show what a system *can* do in a
lab, not what Google or Bing run in production. Patents are `PATENT`: a mechanism Google
filed, never proof of use. IDs continue after batch 3. All read 2026-12-14.

The five research portals (patents.google.com, arxiv.org, aclanthology.org,
research.google/pubs, microsoft.com/research) were not crawled. A focused set was picked on
ranking and retrieval, query fan-out, AI summaries and citation, and LLM relevance judging.

## Google and Bing docs

| ID | Title | URL | Notes |
|----|-------|-----|-------|
| G3 | SEO Starter Guide (already registered) | https://developers.google.com/search/docs/fundamentals/seo-starter-guide | Re-read; last updated 2026-12-01. Used for its "things not to focus on" list. |
| G12 | Introduction to structured data markup | https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data | Last updated 2025-12-10. |
| G13 | Get started with Search Console | https://developers.google.com/search/docs/monitor-debug/search-console-start | Last updated 2025-12-10. Nothing new beyond routine setup; no rule. |
| G14 | Google Search Essentials | https://developers.google.com/search/docs/essentials | Last updated 2025-12-10. Summary page; links out. Nothing new; no rule. |
| B5 | Bing Webmaster Guidelines (Feb 2026 rewrite) | https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a | Page needs JavaScript; body read via SEJ coverage (2026-02-27): https://www.searchenginejournal.com/bing-adds-geo-to-official-guidelines-expands-ai-abuse-definitions/568442/ . Re-read in a browser. |
| B6 | Bing introduces support for data-nosnippet | https://blogs.bing.com/webmaster/October-2025/Bing-Introduces-Support-for-the-data-nosnippet-HTML-Attribute | 2025-10-15. |

## Papers (STUDY)

| ID | Title | URL | Notes |
|----|-------|-----|-------|
| R19 | The Attribution Crisis in LLM Search Results (Strauss, Yang, O'Reilly et al.) | https://arxiv.org/html/2508.00838v1 | 2025. ~14k LMArena search conversations, Mar-Apr 2025, 11 models. This is R5, now read first-hand. Some figures differ between abstract and table. |
| R20 | GEO: Generative Engine Optimization (Aggarwal et al., KDD 2024) | https://arxiv.org/abs/2311.09735 | Lab benchmark (GEO-bench), GPT-3.5 engine plus a 200-query Perplexity subset. Rewrites of source text, not live ranking. |
| R21 | Lost in the Middle (Liu et al., TACL) | https://arxiv.org/abs/2307.03172 | 2023. Multi-document QA and key-value retrieval. |
| R22 | Evaluating Verifiability in Generative Search Engines (Liu, Zhang, Liang, Findings of EMNLP 2023) | https://arxiv.org/abs/2304.09848 | Audited Bing Chat, NeevaAI, Perplexity, YouChat in 2023. Engines have changed since. |
| R23 | Large language models can accurately predict searcher preferences (Thomas, Spielman, Craswell, Mitra) | https://arxiv.org/abs/2309.10621 | Microsoft researchers; reports deploying LLM relevance labelling at Bing. |
| R24 | LLMs are Effective Text Rankers with Pairwise Ranking Prompting (Qin et al., Google, NAACL 2024 Findings) | https://research.google/pubs/large-language-models-are-effective-text-rankers-with-pairwise-ranking-prompting/ | ACL: https://aclanthology.org/2024.findings-naacl.97 . Benchmarks TREC-DL, BEIR. |
| R25 | Measuring Attribution in Natural Language Generation Models (AIS; Rashkin et al., Computational Linguistics 2023) | https://aclanthology.org/2023.cl-4.2/ | Framework for checking generated statements against a named source. |

## Patents (mechanism only)

| ID | Title | Number / URL | Notes |
|----|-------|--------------|-------|
| P7 | Generative summaries for search results | https://patents.google.com/patent/US11769017B1 | Granted 2023-09-26, priority 2022-12-30. Linked to SGE / AI Overviews by press, not by Google. Last 20k characters not read. |
| P8 | Search with stateful chat | https://patents.google.com/patent/US20240289407A1/en | Application, pending; filed 2024-02-27. Often linked to AI Mode by SEOs. |
| P9 | Thematic search | https://patents.google.com/patent/US12158907B1/en | Granted 2024-12-03, filed 2023-05-16. SEJ compares it to query fan-out; Google has not said so. |

## Sent but nothing unique taken

| URL | Why |
|-----|-----|
| learningseo.io | Curated link list, not a primary source. Used only as a pointer. |
| developers.google.com/.../creating-helpful-content | Already G2, re-read in batch 3. |
| G13, G14 | Routine setup and summary pages; nothing beyond existing rules. |
| moz.com (retry) | Not retried: Moz's Domain Authority basics are common knowledge, and the built-in browser was not needed for this batch. |

## Open verification tasks

- B5: read Bing's guidelines page itself in a browser and confirm the NOARCHIVE / NOCACHE wording.
- P7, P8, P9: read the full claims (last part of each page was not read).
- R20: the Perplexity table and text disagree on some gains; quote the table, not the text.
