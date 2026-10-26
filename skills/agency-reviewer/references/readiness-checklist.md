# Handover readiness checklist

## A. Traceability

- [ ] Every in-scope problem (P) has at least one requirement (FR)
- [ ] Every requirement has at least one story (ST), or is met by a stated process change
- [ ] Every story traces to an FR and a P, and names a real role
- [ ] Every success measure points at a P and has a baseline (or "measure in week 1")
- [ ] Every out-of-scope item has a business reason

Matrix:

| P | FR | ST | Criteria count | Measure |
|---|---|---|---|---|

## B. Stories

- [ ] INVEST passes (see `../../agency-architect/references/story-standard.md`)
- [ ] Definition of Ready passes
- [ ] Proposal mode: 3 to 5 stories carry the key flow end to end; delivery mode: no gaps in the story map

## C. Acceptance criteria

- [ ] Given / When / Then, one behaviour each
- [ ] Observable outcomes, concrete values
- [ ] Negative paths present (what is refused, what the user sees)
- [ ] No implementation detail

## D. Edge cases

- [ ] Money, data and trust cases have expected behaviour
- [ ] Each case comes from the client's reality, not a generic list
- [ ] Conflicts, state changes after commitment, partial or late, outside-system failure, field conditions and evidence were considered where relevant

## E. Rules, data, integrations, migration

- [ ] Each rule cited by a story exists (BR-IDs)
- [ ] Each core entity has a state model and a source of truth
- [ ] Each integration has direction, timing, failure behaviour and limits
- [ ] Migration and cutover are described, with an owner for data cleaning

## F. Open items and audience

- [ ] Every assumption and question has an owner; blocking ones are explicit
- [ ] Client-facing sections are plain language; team-facing sections are precise
- [ ] Names of states, roles and entities are consistent across documents
- [ ] The repo's language rules are followed

## Walkthrough question bank

Ask these as a developer or QA would. Any question the pack cannot answer becomes a finding.

**Behaviour:** What exactly happens when two people do this at the same time? What does the user see when it is refused? Can it be undone, and by whom?
**Data:** Where does this field come from? Who creates the record? What happens to existing data from today's spreadsheets or tools?
**Rules:** Which rule wins when two conflict? Are there exceptions the client applies by hand today?
**Integrations:** Which system is the source of truth? What if the other system is down or slow? Is it real time or batch? Who fixes a mismatch?
**Permissions:** Who must not be able to do this? Are there roles we have not named?
**Testing:** How do I test this criterion? What test data do I need? Which environment and accounts?
**Scope:** Is this story needed for the first release, or could it wait? What is the smallest version that still proves the value?
**Operations:** Who supports it after launch? What happens on day one, with old and new processes running side by side?
