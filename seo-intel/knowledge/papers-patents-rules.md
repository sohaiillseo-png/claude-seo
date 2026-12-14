---
name: si-papers-patents-rules
description: Rules from research papers (RP-xx, STUDY) and Google patents (PT-xx, PATENT). Possible mechanisms, not confirmed production behaviour.
version: 0.1 (2026-12-14)
---

# Research papers and patents (v0.1)

Source IDs are in `sources-batch4.md`. Read every rule here with this limit: a paper shows
what a system **can** do in a test; a patent shows what Google **filed**. Neither shows what
Google or Bing run today. Always phrase them as "a paper found" or "a Google patent
describes", never "Google does".

## Papers (RP)

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| RP-01 | Add real quotations, statistics and source citations to key passages; they raised a source's share of generative answers in a lab test. Keyword stuffing did not. | STUDY | R20 | GEO paper: up to ~40% more visibility (quotations best), lower-ranked sources gained most, top-ranked ones sometimes lost. Lab engine, rewritten sources. Agrees with SW-08. Soft CONFLICT with G5 ("no rewriting for AI"): apply as better evidence for readers, not an AI trick. |
| RP-02 | Put the decisive fact early in the page and early in each section; language models use the start and end of long inputs best and the middle worst. | STUDY | R21 | "Lost in the middle". A plausible reason for the ski-ramp citation pattern (AI-03, R3). Mechanism for LLM readers, not proof of Google ranking. |
| RP-03 | Never treat what an AI engine says about a brand or topic as fact in a report; check each cited claim against its source. | STUDY | R22, R19 | R22 (2023): only ~52% of generated sentences were fully supported and ~75% of citations supported their sentence. Supports EB-01 and AI-14 audits. |
| RP-04 | Separate "read by the AI" from "cited by the AI". Bot visits in server logs will exceed citations; do not report one as the other. | STUDY | R19 | Perplexity read a median of ~10 relevant pages per answer and cited fewer; GPT-4o answered 24% of queries with no web visit; Gemini gave no citations in 92% of answers (Mar-Apr 2025). Extends AI-01. |
| RP-05 | Run an LLM-as-judge relevance check (query + page, with a clear intent rubric) before publishing; Bing reports LLM relevance labels match human raters. | STUDY | R23 | Microsoft researchers deployed LLM labelling at Bing for training and evaluation. Prompt wording changed accuracy, so fix and log the prompt. |
| RP-06 | When an LLM compares a page with competitors, ask it to compare two pages at a time, not to score each page alone. | STUDY | R24 | Google researchers: pairwise prompting ranked documents far better than pointwise or listwise prompts. A method for our own tooling, not a ranking claim. |
| RP-07 | Write key claims so each sentence can be checked against one named source on its own (no pronoun-only references, no unstated context). | STUDY | R25, R22 | AIS framework: a statement counts as attributed only if a reader can verify it from the identified source. Matches SW-07 and the claim records in QA-CORE. |

## Patents (PT)

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| PT-01 | Keep claims self-contained and close to their evidence in one passage, so a system that matches summary sentences to supporting passages can link to the page. | PATENT | P7 | P7 links each summary part to a document whose passage verifies it (embedding distance under a threshold), often with an anchor to that passage. Mechanism only. Agrees with MI-05, SW-03. |
| PT-02 | Expect AI summaries to draw on results for related, recent and implied queries, not only the typed query; cover the neighbouring questions inside strong pages. | PATENT + STUDY | P7, P8, R11 | P7 and P8 describe extra queries feeding the answer. Fits AC-01 (most AIO citations outside the top 10). Do not build a page per variant (AI-07, G5). |
| PT-03 | Record location, device, signed-in state and prior queries with every AI Mode check; one check is not the answer every user sees. | PATENT | P8 | P8 (pending) builds a running user state (earlier queries, location, time) and turns it into synthetic queries. Same caution as AI-14. |
| PT-04 | Cover the sub-themes that recur across many top results for a query (cost, areas, options and so on) with clear sections. | PATENT | P9 | P9 groups top results into themes ranked mostly by how many distinct documents mention them, and offers sub-theme follow-up queries. Mechanism only; agrees with TM-04, SW-05. |
| PT-05 | Do not promise that an AI summary will show for a query; a patented design can suppress it when confidence is low. | PATENT | P7 | P7: low confidence (weak support, few trusted documents) can mean results without a summary. Explains part of CT-04's month-to-month swings. |

## Agreement and conflict

- **Agree**: RP-02, RP-07, PT-01 point the same way as SW-02, SW-03, SW-07, AI-03: answer early,
  one checkable fact per sentence, evidence next to the claim.
- **Agree**: PT-02 gives a possible mechanism for AC-01 and R11 (citations from outside the
  original top 10). Still a mechanism, not proof.
- **Soft conflict**: RP-01 vs G5. The GEO paper rewrites text for AI visibility; Google says
  not to rewrite for AI. Both are satisfied by adding real quotes, data and sources that help
  readers. Never invent statistics or quotes to chase RP-01.
- **Dated evidence**: R22 tested 2023 engines; R19 tested early 2025. Re-check before quoting
  their numbers as current.
