# PawWell first release: developer handover pack (v0.9, draft)

**Mode:** delivery (every in-scope requirement should have a story) · **BA:** Sam Rivera · **Tech lead:** Tom Becker · **Requirements:** requirements.md

## 1. Summary
Release 1 gives PawWell one shared schedule across four clinics, online booking for owners, automatic reminders, and invoices created in Xero at check-out.

## 2. Users and roles
| Role | Uses it to | Can | Cannot |
|---|---|---|---|
| Pet owner | Book and manage appointments | Book checkups, vaccinations, dental | Book surgery |
| Front desk | Run the clinic day | Book anything, check out | Change prices |
| Vet | See the day | View schedule | Edit other vets' bookings |

## 3. Key flow
1. Owner books online (replaces the phone call).
2. Owner gets reminders (replaces nothing today).
3. Front desk checks the owner in on arrival.
4. Vet sees the appointment in their day view (replaces the clinic Google Calendar).
5. Front desk checks out and the invoice is created in Xero (replaces typing the invoice a day later).

## 4. User stories

### ST-1: Owner books an appointment online
As a pet owner, I want to book a checkup, vaccination or dental appointment online, so that I do not have to call during office hours.
Traces to: FR-3 · P4
Acceptance criteria
1. Given an open slot at a clinic, when I choose the service, clinic, optional vet and time and confirm, then the appointment is created with status "Booked" and I receive a confirmation SMS and email within 1 minute.
2. The booking page loads fast.
Edge cases
- Two owners book the same slot at the same time.
- Owner tries to book surgery online → surgery is not offered; the owner sees "Call the clinic to book surgery".

### ST-2: Front desk books a surgery room
As front-desk staff, I want to book a surgery room for a vet, so that surgeries do not clash.
Traces to: FR-2 · P1
Acceptance criteria
1. Given a room free from 10:00 to 12:00, when I book it 10:00 to 11:30 for a vet, then the booking is saved with status "Confirmed" and the room shows as busy.
2. Given the room is booked 10:00 to 11:30, when I try to book 11:00 to 12:00, then the booking is refused with "Room already booked 10:00 to 11:30".
3. Bookings are stored in a PostgreSQL table with a unique constraint on room and time range.

### ST-3: Check-out creates the invoice in Xero
As front-desk staff, I want to confirm the services delivered at check-out, so that the invoice goes out the same day.
Traces to: FR-7 · P5
Acceptance criteria
1. Given a completed appointment, when I confirm the services and tap Check out, then an invoice with those services at Xero prices is created in Xero for the owner, and the appointment status becomes "Invoiced".
Edge cases
- Owner not yet in Xero → a contact is created in Xero first, then the invoice.

### ST-4: Owner earns loyalty points
As a pet owner, I want to earn points for each visit, so that I get discounts on future visits.
Traces to: (none)
Acceptance criteria
1. Given a completed visit, when the invoice is created, then the owner earns 1 point per dollar spent.

Other stories: none yet.

## 5. Business rules and states
Appointment: Requested → Booked → Completed → Invoiced; any state before Completed → Cancelled.
BR-1 A surgery room cannot hold overlapping bookings.

## 6. Conceptual data model
| Entity | Key attributes | Related to | Source of truth |
|---|---|---|---|
| Appointment | time, service, status | Owner, Pet, Vet, Room | This system |
| Service and price | name, price | Invoice | Xero |

## 7. Integrations
| System | Direction | Trigger | Data | Timing | Source of truth | On failure | Limits |
|---|---|---|---|---|---|---|---|
| Xero | out | check-out | invoice, contact | real time | Xero for prices and invoices | | |
| SMS provider | out | booking, reminders | messages | real time | this system | retry 3 times, then email | |

## 13. Open questions
| Item | Blocks which story | Owner | Due |
|---|---|---|---|
| Do owners pay a deposit for surgery? | ST-2 | | |
| Which SMS provider? | reminders | Tom Becker | 2026-11-20 |
