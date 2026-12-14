---
name: si-semantic-writing
description: >
  Plan, write or check a page with semantic SEO rules (entities, attributes,
  question headings, one context per page). Every finding cites a rule ID and
  says whether it is Google guidance, a patent, a practitioner framework or
  unverified. Use for "semantic brief", "semantic outline", "check this draft
  for semantic SEO", "entity coverage", or before /write and seo-content-brief.
user-invocable: true
argument-hint: "<topic | draft-file | url> [brief|write|check]"
metadata:
  author: seo-intel (custom layer, draft)
  version: "0.1.0"
  status: draft
  knowledge: ../../knowledge/semantic-seo-rules.md
---

# Semantic content writing (draft v0.1)

Turns the rules in `knowledge/semantic-seo-rules.md` (section A, plus TM-01, TM-02)
into a brief, a draft, or an audit of an existing draft. Read that file and
`knowledge/sources.md` before starting.

## Evidence rules (always)

1. Cite a rule ID for every recommendation (`SW-03`).
2. Show the label next to it. Write `GOOGLE` rules as Google guidance, `PRACTITIONER`
   rules as "practitioner framework (Holistic SEO)", `PATENT` as "possible mechanism",
   and `UNVERIFIED` as "hypothesis, test before relying on it".
3. Never present a `PRACTITIONER` or `UNVERIFIED` rule as a ranking factor.
4. Where a rule has a `CONFLICT` note, state both sides in one line.
5. If something is your own guess, label it `ASSUMPTION`.

## Modes

Pick from the argument; if absent: a file or URL means `check`, a topic means `brief`.

### brief

1. **Source context** (TM-01): ask for, or infer from the homepage, what the site sells or
   does and who it serves. Mark it `ASSUMPTION` if inferred.
2. **Central entity** (TM-02): name the one entity the page is about and its type.
3. **Attributes** (SW-05): list 8 to 20 attributes. For each give relevance, prominence and
   popularity as high/medium/low with the evidence used (autocomplete, People Also Ask,
   competitor headings, Wikidata properties). Unknown popularity stays `unknown`; never
   invent search volumes.
4. **Questions** (SW-06): turn the top attributes into questions.
5. **Outline** (SW-03, SW-04, SW-13): headings as questions, ordered broad to specific;
   include one section placing the entity in its hierarchy (category, types, parts).
6. **Page or section?** (TM-06): for each question, say whether it belongs on this page or
   deserves its own page. If a SERP-overlap check is possible, hand the keyword list to the
   base `seo-cluster` skill and use its result.
7. **Links** (SW-15, TM-03): name the few internal targets and which direction they point
   (outer page to core page).
8. Output the brief as Markdown with a "Rules applied" table (ID, label, how applied).

No word-count targets (SW-16). If the base `seo-content-brief` is used for competitor
data, keep its sections but drop its per-section word counts or mark them as
competitor averages, not targets.

### write

Run `brief` first (or take a given brief), then write following SW-01 to SW-18. After
writing, run `check` on the result and fix every `fail` that belongs to a `GOOGLE` rule.

### check

Score each SW rule as `pass`, `partial`, `fail` or `n/a`, with the quoted line or heading
that shows it. Report:

| Rule | Label | Result | Evidence (quote or location) | Fix |
|------|-------|--------|------------------------------|-----|

Then list fixes ordered: `GOOGLE` fails first, then `PRACTITIONER`, then `UNVERIFIED`
experiments. Do not produce a single numeric "semantic score": the rules carry unequal
and partly unknown weight, and one number would hide that.

## Working with other tools

- **claude-seo `seo-content`**: run it for E-E-A-T and quality; this skill does not repeat it.
- **claude-seo `seo-content-brief`**: competitor fetch and SERP data; merge into `brief`.
- **claude-seo `seo-cluster`**: SERP overlap to settle TM-06 page-or-section questions.
- **seomachine `/write`**: pass the brief from this skill as the research brief. Note that
  `/write` asks for 2000 to 3000+ words; per SW-16 length should follow the questions, so
  tell it to drop that target or treat it as a ceiling.

## Limits

- Several framework terms (central search intent, macro/micro context, contextual flow)
  are not yet sourced; see `sources.md` open tasks. Do not use them as rule names.
- This is a draft. Rules and labels change as sources are added.
