## Review report: PawWell handover pack v0.1 (docs/specs/pawwell-handover.md) · 2026-10-26

**Against:** requirements v0.1 (docs/requirements/pawwell-requirements.md), discovery register, brief. **Checklist:** readiness-checklist A to F and the Definition of Ready. **Verdict: NOT READY. 7 blockers open. Return to agency-architect (6) and agency-business-analyst (1).**

**Reviewer assumptions (non-interactive run, could not ask):**
- R1: H0 says scope was declared agreed for this run. The requirements still say "proposed" and list scope as an open decision. I cannot verify the instruction, so this review treats scope as proposed. Question for the human BA: is first-release scope agreed?
- R2: No code exists, so acceptance review (workflow 4) does not apply.

### BLOCKERS (must fix before handover)
- [ ] **Header, H0 / requirements s.8:** the pack treats scope as agreed, but the requirements are "proposed" and H0 has no owner. → fix (agency-business-analyst): the human BA confirms buy-not-build, scope and the no-show target, and sets requirements to "agreed". Otherwise mark the pack "product demo script only".
- [ ] **ST-3 AC2, ST-3 edge "text cannot be delivered", ST-4 AC3:** email goes to anyone with an email address. BR-5 and the Owner entity require email consent. These contradict each other on a legal and trust point. → fix: add "and email consent" to AC2 and the fallback edge case, and name the channel rule in ST-4 AC3.
- [ ] **ST-2 / requirements Non-functional "owners see only their own pets":** no criterion tests it. OQ-4 (how owners prove who they are) is owned by "Tech lead", and the tech lead is TBD. → fix: add a negative criterion (an owner cannot see or book another owner's pet) and name a person for OQ-4.
- [ ] **ST-5 / key flow step 6 / Q4:** "owner pays" has no story and no working assumption. Under the Q4 assumption, most owners pay by card at the desk. If payments do not reach Xero, every invoice shows as unpaid there. → fix: state a marked assumption for desk payments (recorded where, sent to Xero or not), and how bookkeeping reconciles them.
- [ ] **ST-13 (only story for P6 and FR-15):** a one-line story with no criteria. The key flow ends here, so P6 "proved at acceptance" has no test. Open points: what counts as revenue (tax, discounts, credit notes); which vet gets credit when two work on one visit (Invoice holds one vet, charge lines hold one each); whether a vet sees other vets' figures. That last one is in conflict: FR-15 says "Dana, vets", Non-functional says "Dana and the bookkeeper see reports". → fix: write ST-13 in full with these rules; send the visibility conflict to the BA (it touches vet pay, Q5).
- [ ] **ST-11 (data load, 8,000 to 12,000 pets):** no criteria. The pack does not say: what consent value loaded owners get (if "none", text reminders reach almost no one at the pilot, and the P2 target fails); how duplicate owners with cards at two clinics are merged (duplicates break BR-6); who cleans the card data, and the pass mark for go-live. → fix: write ST-11 in full with these as criteria or marked assumptions with owners.
- [ ] **ST-6 (slice 0, ships first):** no criteria, and it depends on unverified A12. It covers rooms only, though it traces to FR-2, which includes surgeons. It does not cover staff who still type the room in the event title without booking the resource. → fix: criteria for a refused overlap, the rooms-only limit and the staff rule; owner and date for confirming A12.

### WARNINGS (should fix)
- [ ] **ST-5 AC4 vs AC5:** "exception list" and "daily list". Are they one list or two? → use one name.
- [ ] **ST-5 AC5 vs Q4 assumption:** surgeries invoiced later, and overnight patients checked out on a later day, land on the uninvoiced list every night. → define a "to be invoiced later" state or exclusion.
- [ ] **ST-5 / key flow:** walk-ins and emergencies with no appointment. How is a visit with charges created? Missed invoices (P5) start here. → add an edge case.
- [ ] **ST-5 AC4:** "sending is retried" has no count, interval or stop point. → state them.
- [ ] **OQ-11 / Appointment state table:** the "No charge" close is open but already used as a block condition. It also decides the "zero uninvoiced at month-end" measure. → resolve or mark as blocking ST-5.
- [ ] **BR-2:** "a surgeon is never in two overlapping appointments" could cover a vet's checkups too, which goes beyond FR-2. Staff entity has no "surgeon" role. → limit BR-2 to surgery bookings or say otherwise.
- [ ] **Section 4 / Section 5:** the states run Completed and Invoiced on Appointment, but Data says an appointment "becomes a visit". Reminder status ("Not reminded", "Reminder failed") has no entity. Vaccination states are linear, though a pet can be booked from Upcoming. → align the names and add a Reminder entity.
- [ ] **ST-8, ST-9:** "Admin" is not a role in the requirements. → name who (Dana or a clinic lead).
- [ ] **ST-7 to ST-10, ST-12:** no criteria. Acceptable in proposal mode, but not before delivery. → write them before slice 1 planning.
- [ ] **Section 7 / Section 8:** items owned by "Tech lead" have no person (tech lead TBD). Q1 to Q10 sit with Agency BA as a block. → name the tech lead.
- [ ] **Whole pack:** no go-live date or per-slice dates. Dependencies (Section 9, texting registration) are not registered with agency-coordinator. → register them before approval.
- [ ] **ST-2 AC4:** no example notice period, so the criterion has no test value. → give one (marked assumption).
- [ ] **Requirements s.5, P3 measure:** "100% reminded" measures the reminders sent, not the pets that come back. The return target is unset. → set it (BA).

### NOTES
- All edge cases are AI-drafted (emergency override, cleaning time, deceased pet, multi-pet message, cross-clinic vet). None is confirmed by Dana. Confirm OQ-1 first, because refusing an emergency surgery is a clinical risk.
- ST-3 AC5 holds two conditions (already started, already cancelled); split it when it is next edited.
- ST-1 needs ST-7 and ST-8 to ship first; they are in the same slice, so this is acceptable.
- No em dashes found; language is plain. The pack is about 4,500 words against a target of about 2,500.

### Traceability
Matrix: docs/reviews/pawwell-traceability.md · orphan problems: 0 · orphan requirements: 0 · orphan stories: 0 · problems with a measure: 6 of 6 (P6 at acceptance only) · stories with full criteria: 5 of 13.

**Routing:** blockers 2 to 7 and all warnings except the P3 measure → agency-architect. Blocker 1, the ST-13 visibility conflict and the P3 measure → agency-business-analyst. Dependencies → agency-coordinator. Re-run this review after the fixes.
