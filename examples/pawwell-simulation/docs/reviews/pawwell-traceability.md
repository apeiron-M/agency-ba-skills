# PawWell traceability matrix · 2026-10-26

Source: requirements v0.1 section 7 and handover pack v0.1. "Criteria" counts acceptance criteria in the pack.

| P | FR | ST | Criteria | Measure (requirements s.5) |
|---|---|---|---|---|
| P1 Surgery double-booking | FR-1, FR-2, FR-3, FR-16, FR-17 | ST-1, ST-6, ST-7, ST-8, ST-11, ST-12 | ST-1: 6; others: 0 | Double-bookings per month: zero |
| P2 No-shows | FR-7, FR-8, FR-16 | ST-3, ST-10, ST-11 | ST-3: 5; ST-10: 0; ST-11: 0 | No-show rate 12% to 7% (target is an assumption) |
| P3 Missed vaccine reminders | FR-9, FR-10, FR-11, FR-16 | ST-4, ST-11 | ST-4: 5; ST-11: 0 | 100% reminded (output, not return; see warning) |
| P4 No out-of-hours booking | FR-1, FR-4, FR-5, FR-6, FR-16 | ST-2, ST-7, ST-9, ST-11 | ST-2: 6; ST-7: 0; ST-9: 0 | 25% of eligible bookings online |
| P5 Late or missing invoices | FR-12, FR-13, FR-14 | ST-5 | ST-5: 6 | 98% same day; zero uninvoiced at month-end |
| P6 No view of what makes money | FR-12, FR-15 | ST-5, ST-13 | ST-13: 0 | At acceptance only; untestable until ST-13 has criteria |

Reverse check: every story ST-1 to ST-13 traces to at least one FR and one P. Every FR-1 to FR-17 has a story. FR-17 is a process change, carried by ST-12.
