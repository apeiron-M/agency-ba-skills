# SparkClean first release: agreed requirements (v1, agreed with Marcus Lee on 2026-11-02)

## Problem and driver
Shifts, hours and proof of service live in WhatsApp and on paper, so cleans are missed, hours are disputed and payroll needs corrections. Marcus wants a first release live in three months.

## Users served in release 1
- Cleaners (140, on their own phones, many prefer Spanish): see and claim shifts, check in and out at the site.
- Supervisors (9): publish shifts, fill gaps, see which sites have not been checked in.
- Office (Marcus and 1 payroll admin): approved hours exported for Gusto.
Not served in release 1: clients (no client portal yet); invoicing changes.

## Named problems
- P1 Missed cleans discovered by clients the next morning, a few every week.
- P2 No proof a site was cleaned when a client disputes it.
- P3 Hours and overtime disputes; payroll corrections every cycle.
- P4 Shift gaps when a cleaner drops out at the last minute.
- P5 No view of profitability per site (out of scope for release 1).

## Scope
In: shift publishing and claiming [P4]; site check-in and check-out with location and photo [P1, P2]; missed check-in alerts to supervisors [P1]; hours approval and export to Gusto [P3].
Out: chatbot (not yet: no measured volume of repeat questions; revisit after release 1); client portal (phase 2); profitability per site (phase 2, needs hours per site from release 1); QuickBooks invoicing (unchanged).

## Functional requirements
- FR-1 Supervisors publish weekly shifts per site; cleaners see open shifts in English or Spanish.
- FR-2 Cleaners claim open shifts; a shift has one cleaner unless the site needs a team.
- FR-3 Cleaners check in and out at the site; the app records time and location, and at least one photo at check-out.
- FR-4 If there is no check-in 30 minutes after a shift starts, the supervisor is alerted.
- FR-5 A cleaner can drop a shift up to 12 hours before it starts; the shift reopens and supervisors are notified.
- FR-6 Supervisors approve hours weekly; approved hours export as a file Gusto can import.
- FR-7 Existing sites, cleaners and recurring schedules are imported before go-live.

## Data
Sites (address, schedule, required team size), cleaners (name, phone, language), shifts, check-ins and check-outs (time, location, photos), approved hours.

## Integrations
- Gusto (stays): approved hours exported as a file for payroll import.
- QuickBooks (stays): not touched in release 1.
- WhatsApp: replaced for shifts; not integrated.

## Constraints and assumptions
- Gusto and QuickBooks stay. [Fixed]
- [Assumption] All cleaners have a smartphone with mobile data. To validate with Marcus.
- [Assumption] Some sites have no mobile signal in the basement. To validate.
- [Assumption] Supervisors stop using WhatsApp for shifts after go-live.

## Success measures
- Missed cleans reported by clients: from a few per week to under 1 per month.
- Disputes with a check-in record: 100%.
- Payroll corrections per cycle: from every cycle to under 2.
- Shifts filled at least 12 hours before start: 95%.
