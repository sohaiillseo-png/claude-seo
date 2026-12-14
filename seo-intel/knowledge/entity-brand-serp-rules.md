---
name: si-entity-brand-serp-rules
description: Entity, Brand SERP and knowledge panel rules (EB-xx), from Kalicube checked against Google docs.
version: 0.1 (2026-12-14, first draft)
---

# Entity and Brand SERP rules (v0.1)

Source IDs are in `sources-batch2.md`. Wording is paraphrased. Rule IDs are stable.

## Glossary (practitioner terms)

- **Brand SERP**: the results page for a search of the brand's or person's name (S10).
- **Entity Home**: one page the entity controls (usually About) that describes it fully and
  that other sources are checked against (S11).
- **Corroboration**: independent sources repeating the same facts as the Entity Home (S12).
- **Claim, Frame, Prove**: state a fact, connect it to the conclusion you want drawn, then get
  third parties to confirm it (S13).
- **Kalicube Process phases**: Understandability, Credibility, Deliverability (S9). Only the
  names were found; the phase content below is inferred from S11-S13.

## Rules

| ID | Rule | Label | Sources | Notes |
|----|------|-------|---------|-------|
| EB-01 | Search the brand name (and each person and sub-brand) and record what the results page and the main AI assistants say before changing anything. | PRACTITIONER | S10, S14 | Baseline step. Cheap and low risk. |
| EB-02 | Pick one page as the Entity Home (About or home page) and state the core facts there plainly: who, what, where, founded, key people, offers. | PRACTITIONER + GOOGLE (partial) | S11, G8 | G8 says Organization markup belongs on the home page or one page that describes the organisation. Google never uses the term "Entity Home". |
| EB-03 | Mark up that page with Organization (or Person) structured data, with `url`, `logo` and `sameAs` links to the profiles that describe the same entity. | GOOGLE | G8 | G8: markup can influence which logo shows in the knowledge panel; it does not promise a panel. |
| EB-04 | Keep the same facts (name, description, role, offers) identical across the site, social profiles, directories and bios. Update all of them when something changes. | PRACTITIONER + GOOGLE (partial) | S10, S14, G10 | G10: the Knowledge Graph draws on public web sources, so conflicting public facts can persist. The "consistency raises confidence" mechanism is Kalicube's model, not a Google statement. |
| EB-05 | Get independent, trusted third parties to state the key facts (corroboration). The website alone is not enough. | PRACTITIONER | S12, S13, S14 | Agrees with S20 (85% of brand mentions in high-intent AI prompts come from third parties, AirOps data, second-hand) and with R1 (users pick recognised brands first). No number of sources is given anywhere. |
| EB-06 | For each important claim (an award, a "best for X" position), state it, link it to the conclusion you want, and prove it with a third-party source (Claim, Frame, Prove). | PRACTITIONER | S13 | Method only. No published test of its effect. |
| EB-07 | When the name is shared with another person or company, separate them explicitly (descriptor, location, field) on the Entity Home and profiles. | PRACTITIONER | S14 | Same idea as SW-12 (disambiguate on first mention). |
| EB-08 | Treat the Brand SERP as a marketing asset: what ranks there should be pages and profiles you control or that support you. Order of work: helpful content, then consistent branding, then SEO packaging. | PRACTITIONER | S10 | S10 says the SEO part is "simple". |
| EB-09 | If you are the entity (or its official representative), claim the knowledge panel and use suggested edits; others use the panel's feedback link. | GOOGLE | G9, G10 | Only possible once a panel exists. |
| EB-10 | Do not promise a client a knowledge panel. Panels are generated automatically when Google has enough information. | GOOGLE | G9, G10 | CONFLICT (soft): Kalicube sells "triggering" panels (S9). Their work can make one more likely; Google says nothing can guarantee one. |
| EB-11 | Do not assume Wikipedia is required for a panel. | UNVERIFIED | S15 | S15 says Google relies less on Wikipedia now; no Google source checked confirms or denies it. |

## Agreement and conflict

- **Agree with Google**: EB-03, EB-09, EB-10 are Google guidance. G10 (facts from public web
  sources) fits Kalicube's focus on consistent public facts (EB-04).
- **Soft conflict**: EB-10 vs Kalicube's promise to trigger panels. Use Google's wording with clients.
- **Agree across sources**: third-party proof (EB-05) is backed from three directions: Kalicube
  (S12, S13), Indig's synthesis (S20) and Indig's UX data (R1: trusted brands chosen first 58% of
  the time).
- **Existing rules**: EB-07 repeats SW-12. EB-02 fits TM-01 (source context first).
