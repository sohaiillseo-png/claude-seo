---
name: si-entity-brand-check
description: "Check how Google and AI assistants understand a brand or person: Brand SERP, knowledge panel, Entity Home, Organization markup, fact consistency and third-party proof. Use for /si-entity-brand-check or when an audit needs a brand/entity section."
user-invocable: true
argument-hint: "<brand or person name> <entity home url>"
metadata:
  version: "0.1.0"
  layer: seo-intel
  knowledge:
    - seo-intel/knowledge/entity-brand-serp-rules.md
    - seo-intel/knowledge/ai-search-strategy-rules.md
    - seo-intel/knowledge/sources-batch2.md
---

# /si-entity-brand-check

Checks the brand or person against rules EB-01..11 and AI-09, AI-10, AI-14. Every
finding cites a rule ID and keeps the rule's label, so a PRACTITIONER rule is never
reported as Google guidance.

## Inputs

1. The exact name, plus any other names (former names, sub-brands, key people).
2. The Entity Home URL (About page or home page). If none is given, propose one.

## Steps

1. **Entity Home (EB-02, EB-03).** Fetch the page. Check that it states who, what,
   where, founded, key people and offers in plain text. Parse JSON-LD: is there an
   Organization or Person block with `name`, `url`, `logo`, `sameAs`? Validate with the
   base plugin's schema tools; do not re-implement them.
2. **Fact consistency (EB-04).** Open each `sameAs` profile the user can share or that is
   publicly fetchable. Build a table: fact, Entity Home value, each profile's value.
   Flag mismatches. Do not log in to any site.
3. **Brand SERP (EB-01, EB-08).** If the user can paste or screenshot the results for the
   name (mobile and desktop), list what ranks, who controls it, and whether a knowledge
   panel shows. Without that data, say the SERP was not checked; never guess it.
4. **Knowledge panel (EB-09, EB-10, EB-11).** If a panel exists, say whether it is claimed.
   Never promise a panel; quote Google's wording (G9).
5. **Third-party proof (EB-05, EB-06, AI-09).** List independent sources that state the
   key claims. For each important claim with no proof, add a Claim, Frame, Prove task.
6. **AI answers (AI-14).** If the user can run them, give 5 prompts (who is X, what does X
   offer, X vs competitor, is X trustworthy, best X for Y). Record engine, date and answer.
   Log wrong or missing facts as tasks.
7. **Name collisions (EB-07).** Note any other entity with the same name and how to separate.

## Output

A table of findings: rule ID, status (pass / partial / fail / not checked), evidence,
label, fix. Then a short task list ordered by effort and impact. Store any new general
claim through `/si-kb add`, and run `/si qa` on the report before handing it over.

## Limits

- Kalicube's phase model is known only by name (sources-batch2 open tasks); do not
  explain its phases beyond EB rules.
- AI assistant answers change run to run; treat one run as a sample.
