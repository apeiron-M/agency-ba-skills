# {Initiative}: requirements and scope

Copy to `docs/requirements/{initiative}-requirements.md` (or the repo's equivalent). Proposal mode: keep every section short; spend the space on sections 5 and 6.

**Client:** {name} · **Prepared by:** {BA} · **Version:** {n} · **Status:** draft / proposed / agreed · **Date:** {date}

## 1. Problem and driver
One or two sentences: the business problem, why now, and the date that matters.

## 2. Users and needs
| User | Today | Need from the first release |
|---|---|---|
Not served in the first release, and why: ...

## 3. Named problems
Reference the discovery register (P-IDs) or list them: problem, evidence, cause.

## 4. Questions and assumptions
Link to the discovery register. List only those that affect scope, each with its status.

## 5. Options and scope decision
| Cause | Options considered | Chosen | Why |
|---|---|---|---|

**In (first release):** item → problem it solves.
**Out (and why):** item → business reason it waits.
**Why this order:** tied to the deadline driver.
**After the first release:** 2 or 3 rough phases, no dates or costs.

## 6. Technology asks
For each technology the client asked for by name: yes / not yet / no, and why. For "not yet": what the first release must collect first, and what the later use would be.

## 7. Functional requirements
| ID | The system (or process) must... | User | Traces to |
|---|---|---|---|
| FR-1 | | | P1 |

## 8. Data
Information the business needs, who owns it, where it lives today. Descriptive, not a schema.

## 9. Integrations
| System | What flows | Direction | Source of truth | Known limits |
|---|---|---|---|---|

## 10. Non-functional needs
Roles and permissions, devices and connectivity, audit trail, migration, availability, compliance.

## 11. Assumptions, risks, dependencies
| Type | Item | Impact if wrong | Validate or mitigate | Owner |
|---|---|---|---|---|
| Assumption | | | | |
| Risk | | | | |
| Dependency | | | | |

## 12. Success measures
| Measure | Baseline | Target | How measured | Proves problem |
|---|---|---|---|---|

## 13. Release acceptance
- [ ] Each in-scope problem has at least one requirement
- [ ] Each requirement traces to a problem and a user
- [ ] Each out-of-scope item has a reason
- [ ] Each assumption has an owner and a validation step

## 14. Handoff notes for the Architect stage
Decisions deferred to the spec or the tech lead, known edge cases, constraints the stories must respect.

## Change log
| Version | Date | Change | Trigger (client info, BA decision) |
|---|---|---|---|

---

**Mapping to a typical first-release proposal** (for example a 3 to 5 page client proposal or an 8 to 12 slide deck):
questions (4) · users and needs (2) · scope in / out / why / phasing (5) · key flow and 3 to 5 user stories (from the handover pack) · assumptions, risks, dependencies (11) · success measures (12) · technology asks such as AI (6) · how AI was used (from `logs/ai-log.md`).
