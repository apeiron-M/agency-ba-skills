# PawWell Veterinary: developer handover pack (first release)

**Version:** 0.1 · **Status:** draft, not yet reviewed (agency-reviewer readiness check still to run) · **Mode:** Proposal · **Stack mode:** agnostic · **Tech lead:** TBD
**Requirements:** [docs/requirements/pawwell-requirements.md](../requirements/pawwell-requirements.md) (FR-1 to FR-17, problems P1 to P6, client questions Q1 to Q10)

**How to read this.** The first release configures an existing cloud veterinary practice system (requirements section 3), plus a Xero link and gap work. So these stories say what must happen, not how to build it. They serve two purposes: the test script for choosing the product, and the acceptance tests after it is configured. Every criterion a product cannot meet out of the box is a gap for the tech lead to size.

**Assumption H0.** The requirements are marked "proposed", but the instruction for this run was that scope is agreed as written. This pack treats the buy-not-build choice and the first-release scope as agreed. The no-show target is still an assumption to agree with Dana.

## 1. Key flow: from booking to Dana's report

All four clinics are in Columbus, Ohio, so every time in this pack is US Eastern time.

| # | Actor | Step | System or manual | Replaces today | Outside system |
|---|---|---|---|---|---|
| 1 | Pet owner | Opens the booking page on a phone, picks clinic, visit type, pet and a free time | System | Phone call during office hours | None |
| 2 | System | Saves the booking in the clinic's schedule, checking room and surgeon clashes | System | Typing into one of four Google Calendars; room name in the event title | None |
| 3 | System | Sends a reminder by text or email; owner confirms or cancels | System | Nothing (no reminders today) | Text and email service |
| 4 | Front desk | Checks the pet in on arrival | System | Pulling the paper card | None |
| 5 | Vet or tech | Records services and products given, and the next vaccine due date | System | Vet's personal spreadsheet; due date on the paper card | None |
| 6 | Front desk | Checks out: invoice built from the visit record; owner pays | System | Typing the invoice into Xero a day or two later | None |
| 7 | System | Sends the invoice to Xero | System | Retyping | Xero |
| 8 | Front desk | Works the daily list of visits with no invoice in Xero | System list, manual follow-up | Nothing (missed invoices go unnoticed) | Xero |
| 9 | System | Reminds owners of vaccines coming due, and again when overdue | System | Monthly phone round through the paper cards | Text and email service |
| 10 | Dana | Opens the monthly revenue report by service, clinic and vet | System | Nothing (no view today) | Xero holds the money record |

```mermaid
flowchart LR
  A[Owner books online] --> B[Schedule checks room and surgeon]
  B --> C[Reminder: confirm or cancel]
  C -->|cancel| F[Slot freed]
  C -->|confirm or no reply| D[Check-in]
  D --> E[Vet or tech records charges and next vaccine due]
  E --> G[Checkout: invoice from visit]
  G --> H[(Xero)]
  H -->|failure| I[Daily uninvoiced list]
  E --> J[Vaccine due and overdue reminders]
  H --> K[Monthly revenue report]
```

## 2. Stories in full

### ST-1: Surgery booking that clashes on room or surgeon is refused
As a front-desk staff member, I want the schedule to refuse a surgery booking that clashes on room or surgeon, so that no surgery is pushed because a room or surgeon was double-booked.
Traces to: FR-2, FR-3 · P1        Priority: Must        Release: 1

Acceptance criteria
1. Given surgery room 1 at Clinic A is free from 09:00 to 11:00 and Dr. Lee has nothing booked then, when I book a spay for that slot with room 1 and Dr. Lee, then the booking is saved and shows in the Clinic A view, Dr. Lee's view and the room 1 view.
2. Given the "Dental" type has a default length and needs a room and a surgeon, when I choose that type and a start time, then the end time is filled from the default length and the booking cannot be saved until a room and a surgeon are chosen.
3. Given room 1 at Clinic A is booked from 09:00 to 11:00, when anyone books room 1 for 10:30 to 12:00, then nothing is saved and the screen names the clashing booking (time, room, surgeon). There is no option to save anyway.
4. Given Dr. Lee is booked for surgery at Clinic A from 09:00 to 11:00, when staff at Clinic B book her for 10:00 to 11:30 in a Clinic B room, then the booking is refused with the same message.
5. Given two staff members try to book the last free time in room 2 at the same moment, when both save, then exactly one booking is saved and the other person sees the clash message.
6. Given an existing surgery, when I lengthen it so it overlaps the next booking in that room, then the change is refused and the original times stay.

Edge cases
- Emergency surgery needs a room that is already booked → no override in the first release [Assumption, OQ-1]. Staff move or cancel the existing booking, then book the emergency. Both changes record who made them and when.
- One surgery ends at 11:00 and the next starts at 11:00 → allowed. Cleaning time between surgeries is not known (OQ-2).
- Vet is rostered at two clinics on the same day → allowed when times do not overlap. Travel time between clinics is not enforced (OQ-3).

Rules: BR-1, BR-2 · Data: appointment, appointment type, room, staff member, clinic · Out of scope: techs and equipment as bookable resources (Q6 assumption: room plus surgeon only)

### ST-2: Owner books a routine visit online at any hour
As a pet owner, I want to see open times and book a checkup or vaccination from my phone at any hour, so that I do not have to call the clinic during office hours.
Traces to: FR-4, FR-5, FR-6 · P4        Priority: Must        Release: 1

Acceptance criteria
1. Given I am an existing owner on a phone browser at 22:00 on a Sunday, when I choose Clinic B, "Vaccination", my pet and a free time, then the booking is saved, I see the date, time, clinic and pet, and that time is no longer offered to anyone else.
2. Given my online booking is saved, when Clinic B's front desk views that day, then the booking shows within 1 minute marked "Online", with no re-entry by staff. [Assumption: "at once" in FR-6 means within 1 minute]
3. Given visit types PawWell has not opened online (surgery always; dental, sick visits and new patients per the Q7 assumption), when I browse, then those types are not offered and I see the clinic's phone number.
4. Given Clinic B's minimum notice period, when I look for a time that starts sooner than that, then the time is not offered.
5. Given someone else takes the time I picked while I am booking, when I submit, then no booking is created and I see "This time was just taken" with the next free times.
6. Given an online booking, when front-desk staff move or cancel it, then the schedule shows the change and records the staff member and the time of the change.

Edge cases
- Person not matched to an existing owner record → no online booking; they see the clinic's phone number. How owners prove who they are is open (OQ-4).
- Pet recorded as deceased → it cannot be chosen.
- Vet covers two clinics → online times at each clinic come only from the days that vet is rostered there.
- Staff move an online booking → whether the owner is told automatically is not stated (OQ-5). Until answered, staff phone the owner.

Rules: BR-3, BR-4 · Data: owner, pet, appointment, appointment type, clinic, roster · Out of scope: payment or deposit at booking; native app; chatbot

### ST-3: Owner confirms or cancels from an appointment reminder
As a pet owner, I want a reminder before my appointment that lets me confirm or cancel, so that I do not forget, and the clinic can give a slot I cannot use to someone else.
Traces to: FR-7 · P2        Priority: Must        Release: 1

Acceptance criteria
1. Given an appointment and an owner with text consent, when the reminder time is reached (48 hours before [Assumption, Dana to set]), then the owner gets a text with pet name, clinic, date, time and a way to confirm or cancel.
2. Given the owner has no text consent but has an email address, when the reminder time is reached, then the same reminder goes by email.
3. Given the owner confirms, when front desk views the schedule, then the appointment shows "Confirmed".
4. Given the owner cancels, when the cancel is received, then the appointment shows "Cancelled by owner", and the time becomes free in the schedule and online (if the type is bookable online).
5. Given the appointment has already started or was already cancelled, when the owner tries to cancel, then nothing changes and the owner sees "This appointment can no longer be changed online. Please call" with the clinic number.

Edge cases
- One owner, three pets booked the same morning at the same clinic → one message lists all three, and each can be confirmed or cancelled.
- Owner has neither text consent nor email → no reminder; the appointment shows "Not reminded" on the front desk's day view [Assumption, OQ-6].
- Text cannot be delivered (wrong number) → the appointment shows "Reminder failed"; email is tried if one exists.
- Owner replies STOP → text consent is withdrawn and the date recorded; later reminders go by email only.
- Booking made inside the 48 hours → one reminder is sent right after booking [Assumption].

Rules: BR-5, BR-6 · Data: owner contact and consent, appointment, reminder · Out of scope: no-show fees (out of the first release)

### ST-4: Owners reminded of vaccines due; front desk works the overdue list
As a front-desk staff member, I want due and overdue vaccine reminders sent without the monthly card round, and a list of overdue pets with no booking, so that pets due a vaccine come back.
Traces to: FR-9, FR-10, FR-11 · P3        Priority: Must        Release: 1

Acceptance criteria
1. Given a vet records a rabies vaccine given on 15 November, when the visit is saved, then the pet's next rabies due date is set from PawWell's default interval for that vaccine, and the vet can change it before saving.
2. Given a vaccine without a default interval, when the vet saves without a next due date, then the save is refused with "Next due date required for this vaccine".
3. Given a pet's vaccine is due in 30 days [Assumption, Dana to set] and the pet has no future vaccination booking, when that day is reached, then the owner gets a reminder with the pet name, vaccine, due date and the booking page link.
4. Given the due date has passed, the vaccine was not given and nothing is booked, when 14 days have passed [Assumption], then the owner gets one overdue reminder and the pet appears on its clinic's overdue list.
5. Given a pet on the overdue list, when the owner books a vaccination, then the pet leaves the list that day and no further overdue reminders go out.

Edge cases
- Pet marked deceased → all its reminders stop at once; it never appears on the list; its future appointments are cancelled with no message to the owner [Assumption, OQ-7].
- Loaded pet has no due date on its card → no reminder; the pet is flagged so staff fill in the due date at its next visit.
- Owner has two pets due in the same week → one message covering both.
- Pet seen at more than one clinic → it appears on the overdue list of the clinic of its last visit [Assumption, OQ-8].

Rules: BR-6, BR-7 · Data: pet, vaccination due, vaccine list with default intervals, owner consent · Out of scope: full vaccination history and clinical notes (phase 2, Q1)

### ST-5: Visit charges become a Xero invoice without retyping
As a front-desk staff member, I want the invoice built from what the vet recorded and sent to Xero at checkout, so that every visit is invoiced on the day and nobody retypes it.
Traces to: FR-12, FR-13, FR-14 · P5        Priority: Must        Release: 1

Acceptance criteria
1. Given a pet is checked in, when the vet or tech adds services and products from PawWell's price list on the exam room device, then each line shows on the visit with its price-list price and the vet's name.
2. Given charges are recorded, when front desk checks the owner out, then an invoice is created from those lines with no re-entry, showing the clinic and the vet.
3. Given an invoice is finalized, when it is sent, then within 15 minutes [Assumption] Xero holds one invoice with the same owner, lines, total and clinic, and the invoice shows "In Xero".
4. Given Xero is unavailable or rejects the invoice, when the send fails, then the invoice shows "Not in Xero" with the reason, sending is retried, and the visit appears on that clinic's exception list for the day.
5. Given a visit marked completed with no invoice in Xero by the clinic's closing time, when front desk opens the daily list, then the visit is on it with pet, owner, vet and time.
6. Given a visit with no charges recorded, when front desk tries to check out, then no invoice is created and staff see "No charges recorded for this visit".

Edge cases
- A retry after a timeout → Xero still holds only one invoice for the visit.
- Owner not yet a Xero contact → matched or created on first send. The matching rule (name, phone or email) is open (OQ-9).
- Mistake found after the invoice reached Xero → not edited in the practice system. The correction route (credit note in Xero or in the practice system) is open (OQ-10).
- A visit that is genuinely free (for example a recheck) → staff need a "No charge" close with a reason, so it leaves the daily list (OQ-11).

Rules: BR-8, BR-9 · Data: visit, charge line, price list, invoice, Xero contact · Out of scope: payment plans; payments flowing to Xero depend on Q4

## 3. Other stories

| ID | Story | Traces to | Priority | Slice |
|---|---|---|---|---|
| ST-6 | Surgery rooms set up as bookable room resources in Google Calendar, which refuse overlaps, until cut-over | FR-2 (stop-gap), P1 | Must | 0 (now) |
| ST-7 | Front desk sees one schedule across four clinics, viewable by clinic, vet and room | FR-1, P1 P4 | Must | 1 |
| ST-8 | Admin sets each appointment type's default length and needed resources | FR-3, P1 | Must | 1 |
| ST-9 | Admin sets which visit types, clinics and notice periods are bookable online | FR-5, P4 | Must | 2 |
| ST-10 | Front desk marks a no-show; Dana sees the no-show rate by clinic and month | FR-8, P2 | Must | 1 |
| ST-11 | Active owners, pets, vaccine due dates and future appointments loaded before each clinic goes live | FR-16, P1 to P4 | Must | 1 |
| ST-12 | Old clinic calendars become read-only at each clinic's cut-over | FR-17, P1 | Must | 1 |
| ST-13 | Dana and each vet see revenue by service, clinic and vet for any month | FR-15, P6 | Must | 3 |

**Order.** Slice 0 stops surgery clashes now. Slice 1 is the pilot clinic: schedule, clash rules, data load, reminders, no-shows (ST-1, ST-3, ST-7, ST-8, ST-10 to ST-12). It tests the riskiest assumptions first: that the chosen product locks rooms and surgeons across clinics, and that card data loads well enough to remind owners. Slice 2 adds online booking and vaccine reminders (ST-2, ST-4, ST-9). Slice 3 adds checkout to Xero and reporting (ST-5, ST-13); the Xero link can be built alongside Slice 1. The other three clinics follow the pilot before the deadline (Q2 assumption).

## 4. States and rules

**Appointment** (core entity)

| From | To | Triggered by | Blocked when |
|---|---|---|---|
| (new) | Booked | Front desk, or owner online | Room or surgeon clash (BR-1, BR-2); type or time not open online (BR-3, BR-4) |
| Booked | Confirmed | Owner, from the reminder | Appointment already started |
| Booked or Confirmed | Cancelled | Owner (reminder or booking page) or front desk | Appointment already started (owner only) |
| Booked or Confirmed | Checked in | Front desk | |
| Booked or Confirmed | No-show | Front desk, after the start time | |
| Checked in | Completed | Vet, tech or front desk at checkout | No charges and no "No charge" reason (OQ-11) |
| Completed | Invoiced | System, when the invoice is in Xero | Xero send failed: stays Completed and listed (FR-14) |

Moving a booking keeps its state and records who moved it and when.

**Invoice:** Draft → Finalized → In Xero, or Finalized → Not in Xero (retried; listed daily) → In Xero.

**Vaccination due:** Upcoming → Reminded → Overdue (listed) → Booked → Given (a new due date starts). A pet marked deceased ends every state with no message.

**Rules**
- BR-1: A surgery room is never in two overlapping appointments.
- BR-2: A surgeon is never in two overlapping appointments, across all four clinics.
- BR-3: Owners book online only the visit types and clinics PawWell opens. Surgery is never bookable online.
- BR-4: Online times start no sooner than the clinic's notice period, and only when a suitable vet is rostered.
- BR-5: Messages go only by a channel the owner has consented to. STOP withdraws text consent.
- BR-6: One owner gets one message per occasion, covering all their pets. A deceased pet gets no messages.
- BR-7: Every vaccine given sets that pet's next due date for that vaccine.
- BR-8: Invoice lines come only from charges recorded on the visit at price-list prices.
- BR-9: One visit gives at most one invoice in Xero. Once in Xero, an invoice is not edited in the practice system.

## 5. Data

| Entity | Key facts (business terms) | Related to | Source of truth |
|---|---|---|---|
| Owner | Name, phone, email, text consent and date, email consent | Has one or more pets | Practice system |
| Pet | Name, species, home clinic, alive or deceased | Belongs to one owner; has visits and vaccine due dates | Practice system |
| Clinic | Name, phone, opening hours, notice period for online booking | Has rooms and rostered staff | Practice system |
| Room | Name, clinic, surgery or exam | Belongs to one clinic (Q9 assumption) | Practice system |
| Staff member | Name, role, clinics and days rostered | Vets may be rostered at two clinics | Practice system |
| Appointment type | Name, default length, resources needed, bookable online or not | Used by appointments | Practice system, values set by Dana |
| Appointment | Pet, type, clinic, room, vet, start, end, state, booked by (online or staff), change history | One pet; becomes a visit at check-in | Practice system |
| Vaccination due | Pet, vaccine, due date, reminders sent | One pet | Practice system |
| Visit and charge lines | Pet, vet, clinic, date, services and products with price | From one appointment; gives one invoice | Practice system |
| Price list item | Service or product, price, revenue category | Used by charge lines | Practice system, approved by Dana |
| Invoice | Owner, lines, total, clinic, vet, Xero status | From one visit | Xero for money; practice system for the visit link |

## 6. Integrations

| System | What flows | Timing | Source of truth | On failure |
|---|---|---|---|---|
| Xero | Invoices out, with owner contact and clinic; payments subject to Q4 | Within 15 minutes of checkout [Assumption] | Xero for accounting; Dana's constraint, not negotiable | Invoice marked "Not in Xero" with reason; automatic retry with no duplicates; daily list per clinic (FR-14) |
| Text and email service | Reminders out; confirm, cancel and STOP replies back | Scheduled; replies acted on within 5 minutes [Assumption] | Practice system holds consent and appointment state | Undelivered text: "Reminder failed" on the appointment and email tried. Texting cannot start until US carrier registration is approved |
| Google Calendar (four clinic calendars) | Stop-gap: room resources now. At cut-over: one-time export of future appointments | Once per clinic at cut-over | Google Calendar until cut-over, then the practice system | Exported appointments that do not match a pet or room go on a list for clinic staff to fix before go-live; calendars become read-only |

## 7. Implied needs and open questions

Nothing in this table is in the requirements as stated. Each row carries the working assumption used in the stories above.

| ID | Item | Affects | Working assumption | Owner |
|---|---|---|---|---|
| OQ-1 | Can an emergency surgery override a booked room or surgeon? | ST-1 | No override; staff move the other booking first | Dana |
| OQ-2 | Is cleaning or turnover time needed between surgeries in a room? | ST-1, ST-8 | None | Dana, clinic leads |
| OQ-3 | Must the schedule allow travel time for a vet moving between clinics on one day? | ST-1, ST-7 | No | Dana |
| OQ-4 | How does an owner prove who they are when booking online? | ST-2 | Product's standard method, matched to the loaded owner record | Tech lead |
| OQ-5 | When staff move or cancel a booking, is the owner told automatically? | ST-2, ST-3 | Staff phone the owner | Dana |
| OQ-6 | Implied need: owners with no consented channel show as "Not reminded" for the front desk | ST-3 | Yes | Agency BA |
| OQ-7 | Wording and handling when a pet has died, including cancelling its appointments | ST-4 | Cancel silently, no messages | Dana |
| OQ-8 | Which clinic follows up an overdue pet seen at several clinics? | ST-4 | Clinic of last visit | Dana |
| OQ-9 | How are owners matched to existing Xero contacts? | ST-5 | Rule set by the bookkeeper | Bookkeeper |
| OQ-10 | How is an invoice corrected after it reaches Xero? | ST-5 | Credit note, route to agree | Bookkeeper |
| OQ-11 | Implied need: closing a visit as "No charge" with a reason | ST-5 | Allowed for front desk | Dana |
| OQ-12 | Reminder timings: appointment 48 hours before, vaccine 30 days before, overdue 14 days after | ST-3, ST-4 | As stated | Dana |
| OQ-13 | Implied need: owner text consent is captured at booking and check-in | ST-3, ST-11 | Yes; legal check of US texting rules | Dana |
| Q1 to Q10 | Client questions in the requirements, section 1 | All | As stated there | Agency BA |

Q4 (how owners pay), Q6 (what a surgery booking needs) and Q7 (which types go online) change ST-5, ST-1 and ST-2 most. Send them first.

## 8. Decisions for the tech lead

| Decision | Driven by | Constraint |
|---|---|---|
| Which practice management product to buy | FR-1 to FR-17; this pack's criteria are the demo script | Must keep Xero; four clinics; live by Dana's deadline |
| For each criterion the product cannot meet: configure, change process, or build | Gaps found at the demo | Custom work only for gaps (requirements section 3) |
| How invoices reach Xero: the product's own link or a separate connector | FR-13, FR-14, BR-9 | One Xero organization (Q3 assumption); no duplicate invoices |
| How the revenue report is produced: product reporting, Xero, or a separate report | FR-15 | Must split by service, clinic and vet; vets' spreadsheets retire |
| Texting provider and US carrier registration | FR-7, FR-10 | Registration lead time sits on the critical path |
| How card data is captured and loaded | FR-16 | 8,000 to 12,000 active pets (Q8 assumption); one clinic at a time |
| Devices for recording charges in exam rooms | FR-12 | Shared device per exam room (assumption A15), not yet checked on site |
| Google Workspace room resources for the stop-gap | ST-6 | Only possible on a business Workspace account (assumption A12) |

## 9. What we need from the client

| Need | For | Owner |
|---|---|---|
| Answers to Q1 to Q10 and OQ-1 to OQ-13 | Stories and product demo | Dana |
| Choice and contract of the practice system | Every configuration story | Dana |
| Admin access to Xero and the four Google Calendars | ST-5, ST-6, ST-11 | Dana |
| Approved appointment types with lengths, price list with revenue categories, vaccine intervals, reminder wording | ST-1 to ST-5, ST-8, ST-13 | Dana |
| One lead per clinic, and time from front-desk staff to complete card data | Pilot, ST-11 | Dana, clinic leads |
| Pilot clinic and go-live dates per clinic, avoiding busy periods | Slicing, ST-12 | Dana |
| Legal check of US texting consent | ST-3, ST-4 | Dana |

These still need to be registered with agency-coordinator. That has not been done in this run.

## Next steps

1. Run agency-reviewer (readiness check and developer walkthrough rehearsal). This pack is not ready for the team until it passes that review.
2. Walkthrough agenda: key flow (5 minutes), ST-1 to ST-5 with criteria and edge cases, open questions, tech-lead decisions, client needs.
3. Stack-agnostic run: this pack is the deliverable. agency-developer applies only once the product is chosen.

## Change log

| Version | Date | Change | Trigger |
|---|---|---|---|
| 0.1 | 2026-10-26 | First draft from requirements v0.1 | Non-interactive AI draft for human BA and tech lead review |
