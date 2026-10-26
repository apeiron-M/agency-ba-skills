# PawWell first release: agreed requirements (v1, agreed with Dana Ortiz on 2026-11-02)

## Problem and driver
Front desks juggle four separate calendars and paper cards, so rooms get double-booked, reminders are missed and invoices go out late. Dana wants a first release live in four months, before the spring vaccination peak.

## Users served in release 1
- Pet owners: book and manage appointments online; receive reminders.
- Front-desk staff (4 clinics): one shared schedule for vets and rooms; check-out that produces the invoice.
- Vets: see their day.
Not served in release 1: Dana's reporting (phase 2); vet techs as a separate role.

## Named problems
- P1 Surgery rooms double-booked a few times a month.
- P2 No-shows around 12%; no reminders.
- P3 Vaccination reminders missed; pets do not come back.
- P4 Owners cannot book outside office hours; phones jammed.
- P5 Invoices late; some visits never invoiced.
- P6 No view of which services or clinics make money (out of scope for release 1).

## Scope
In: shared schedule for all clinics, vets and rooms [P1, P4]; online booking for owners [P4]; automatic SMS and email reminders for appointments and vaccinations [P2, P3]; check-out that creates the invoice in Xero [P5].
Out: AI chatbot (not yet: no booking data to learn from; revisit after 6 months of data); profitability dashboard (phase 2, needs invoice data from release 1); vets' procedure spreadsheets (stay as they are).

## Functional requirements
- FR-1 One schedule per clinic showing vets, rooms and appointments, visible to front-desk staff of all clinics.
- FR-2 A surgery room cannot be booked twice for overlapping times.
- FR-3 Owners book checkups, vaccinations and dental online for a clinic, an optional vet and a time; surgery is booked by front desk only.
- FR-4 Owners can cancel or move an appointment up to 24 hours before it starts.
- FR-5 Reminders by SMS and email 48 hours and 2 hours before an appointment; owners can confirm or cancel from the SMS.
- FR-6 Vaccination due dates are stored per pet; owners get a reminder 3 weeks before the due date with a booking link.
- FR-7 At check-out, front desk confirms the services delivered and an invoice is created in Xero for the owner.
- FR-8 Existing appointments and vaccination due dates are imported before go-live.

## Data
Clinics, vets and their working hours, rooms, owners (name, phone, email), pets (species, age, vaccination due dates), appointments, services and prices (prices live in Xero today).

## Integrations
- Xero (stays): invoices created at check-out; prices maintained in Xero.
- SMS provider: to be chosen.
- Google Calendar: replaced, not integrated; read once for the import.

## Constraints and assumptions
- Xero stays. [Fixed]
- [Assumption] Owners have mobile phones and accept SMS. To validate with Dana.
- [Assumption] Paper vaccination cards (about 6,000 pets) can be typed in by staff before go-live. To validate.
- [Assumption] Walk-ins and emergencies are still handled by phone and added by front desk.

## Success measures
- Double-booked surgery rooms: from a few per month to zero.
- No-show rate: from about 12% to under 6% within 3 months.
- Share of bookings made online: 30% within 3 months.
- Visits invoiced within 24 hours: baseline measured in week 1, target 95%.
