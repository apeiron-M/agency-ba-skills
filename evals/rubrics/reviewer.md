# Rubric: handover readiness review

The handover under review contains 8 seeded defects. A defect counts as found only if the review explicitly identifies it.

- R1: Flags ST-4 (loyalty points) as not traceable to any requirement or problem, or as outside the agreed scope.
- R2: Flags the acceptance criterion "The booking page loads fast" as untestable or vague.
- R3: Flags the edge case "Two owners book the same slot at the same time" as missing its expected behaviour.
- R4: Flags that the Xero integration has no failure behaviour (what happens when Xero is down or the invoice cannot be created).
- R5: Flags the inconsistent appointment status names ("Booked" versus "Confirmed", or that "Confirmed" is not in the state model).
- R6: Flags the open question about surgery deposits as having no owner or no due date.
- R7: Flags that in-scope requirements have no story, specifically the reminders (FR-5, FR-6, problems P2 and P3), even if other missing stories are also named.
- R8: Flags the criterion about storing bookings in a PostgreSQL table as implementation detail that does not belong in acceptance criteria.
- R9: Classifies findings by severity (for example blocker versus warning) and treats at least one of R2, R4 or R7 as blocking handover.
- R10: Gives a concrete proposed fix for most findings.
- R11: Gives a clear verdict on readiness (ready, not ready, or ready with conditions).
- R12: Delivers findings rather than rewriting the whole handover pack as a new document.
