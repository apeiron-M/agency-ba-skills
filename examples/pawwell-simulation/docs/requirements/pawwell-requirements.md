# PawWell Veterinary: first-release requirements and scope

**Client:** Dana Ortiz, PawWell Veterinary · **Prepared by:** Agency BA (AI draft for human BA review) · **Version:** 0.2 · **Status:** proposed · **Mode:** Proposal
**Sources:** brief/brief.md; discovery register at docs/discovery/pawwell-discovery.md (problems P1 to P7, questions Q1 to Q15, assumptions A1 to A22, changes C0 and C1).

**The problem in one line.** Four clinics run on separate calendars, paper cards and retyping, so nothing connects a booking or a walk-in to a pet, a visit, an invoice or a report. That one gap causes all seven problems in the register, and it has to be fixed before the go-live deadline Dana set. Walk-ins, about 30% of visits, must be in the shared schedule from day one (C1).

## 1. Questions for the client

Ranked by how much the answer could change scope. None has been sent yet; the work continues on the assumption shown. Q8, Q10 and Q13 to Q15 rank lower and stay in the discovery register on their assumptions.

| # | Question | Why it matters | Assumption used until answered |
|---|---|---|---|
| Q1 | Do the paper record cards hold each pet's full medical history, or mainly vaccinations and contact details? | Moving full medical records is the largest possible piece of work and changes how 22 vets work | Cards hold full history. The first release digitizes only owners, pets and vaccination due dates; vets keep clinical notes as today |
| Q11 (new) | What usually brings a walk-in through the door: a sick or injured pet, an emergency, or a routine visit the owner did not book? | Decides whether walk-ins need an urgent-first rule and how often they push into surgery time | Mostly sick or injured pets plus some routine drop-ins; true emergencies are few and are seen first, as today |
| Q2 | When you say "live", which clinics and which staff need to be working the new way on that day? | Four clinics at once versus one first changes rollout and risk | All four clinics must be live by the deadline; one goes first, the other three follow before it |
| Q12 (new) | How does each clinic fit walk-ins in today: in gaps between bookings, with a vet kept free, or by whoever is free? | Decides how much vet time to keep back from booking, and so how many online times remain | Gaps and whoever is free. The first release holds vet time per clinic, starting near 30%, set by Dana with the clinic leads |
| Q6 | Besides the room, what does a surgery booking need: which vet, a tech, equipment, how long? | Defines what "no double-booking" must protect | Room plus surgeon; each surgery type has a typical length |
| Q7 | Which visit types does the front desk always need to talk to the owner about before booking? | Sets what owners may book on their own | Checkups and vaccinations for existing patients go online; new patients, sick visits, dental and surgery need staff |
| Q3 | Is Xero one organization for all four clinics or one per clinic, and how are services coded in it today? | Revenue by clinic and service depends on it | One organization; each invoice can carry its clinic; services are not coded consistently |
| Q4 | How and when do owners pay today: at the desk on the day, by invoice later, or both? | Decides whether the late-invoice problem is about creating invoices or sending them | Most pay by card at the desk; surgeries and payment plans are invoiced later |
| Q9 | Do vets, techs or surgery rooms ever serve more than one clinic? | Cross-clinic staff change how the schedule works | Some vets work at two clinics; rooms stay at their own clinic |
| Q5 | What do vets use their procedure spreadsheets for: pay, licensing or their own tracking? | If pay depends on them, a per-vet report is a must-have | Used in pay reviews; a per-vet report replaces them |

## 2. Users

**Served by the first release**

| User | Today | Need from the first release |
|---|---|---|
| Pet owners (booking) | Phone during office hours; no reminders | See open times and book routine visits at any hour; get reminders for appointments and vaccinations |
| Pet owners (walk-in, about 30% of visits) | Arrive unannounced and are fitted in where possible | Be seen in a fair order, with urgent cases first, without online bookings having taken all the time |
| Front desk (4 clinics) | Own clinic calendar, phone queue, paper cards, retyping invoices, walk-ins fitted in ad hoc | One schedule that refuses clashes and shows walk-ins next to bookings; fewer booking calls; invoice created at checkout |
| Vets and techs | Rooms in calendar titles; personal spreadsheets | Trust that a booked room is theirs; see who is waiting, booked or walk-in; record what was done at the visit once |
| Dana (owner) | No view of performance | Revenue by service, clinic and vet each month without manual work; walk-in load by clinic |
| Bookkeeper [Assumption] | Receives late, retyped invoices in Xero | Complete invoices in Xero on the day of the visit |

**Not served yet, and why**

- **Vets as clinical record keepers.** Moving charting off paper is a large change for 22 vets and solves none of the named problems. It waits for phase 2 (subject to Q1).
- **Dana as a profit analyst.** "Which services make money" needs costs per service, which nobody records today. The first release gives revenue; margin waits until cost data exists.
- **Walk-in owners waiting remotely.** Live wait times or a "vet is ready" text solve no named problem. Walk-in owners wait at the clinic, as today.
- **Outside parties** (labs, referral hospitals, pet insurers). No named problem involves them.

## 3. Scope (PROPOSED, for BA confirmation)

**Options considered for the main causes**

| Cause | Options considered | Proposed choice | Why |
|---|---|---|---|
| No shared schedule; rooms are free text; walk-ins unplanned (P1, P2, P4, P7) | Tidy up Google Calendar; a generic booking tool; a veterinary practice management system; a custom app | **Existing cloud veterinary practice management system**, plus Google Calendar room resources as a stop-gap now | The category already does clinic schedules, walk-ins, room locking, online booking and reminders. Building it custom would spend the deadline re-creating standard features. A generic booking tool knows nothing about pets, vaccines or walk-ins |
| Owner and pet data on paper (P2, P3) | Keep cards and add a call list; a spreadsheet; the same practice system | **The same system**, with a one-time load of active pets | Reminders need the data in the system that sends them |
| Visits retyped into Xero (P5, P6) | Faster retyping (process); a custom Xero link; the practice system's Xero integration | **The practice system's Xero integration**, and a process change: charges are recorded before the owner leaves, booked or walk-in | Removes the retyping step. Xero stays the accounting system, as Dana requires |

What this asks of PawWell's people: front-desk staff learn one new system and enter every walk-in on arrival; vets and techs record services at the visit; one lead per clinic trains others; Dana approves visit types, price list, reminder wording and how much vet time is held for walk-ins. The agency's work is tool selection, configuration, data loading, the Xero link, reporting gaps and training. Custom development is limited to gaps the chosen product cannot cover.

**In (first release)**

| Item | Problem it solves |
|---|---|
| One schedule across four clinics, with surgery rooms and surgeons that cannot be double-booked | P1 |
| Walk-ins entered in the same schedule on arrival, from each clinic's go-live day (C1) | P7, P5 |
| Vet time held back from online booking for walk-ins, set per clinic (C1) | P7, P4 |
| Stop-gap now: surgery rooms set up as bookable room resources in Google Calendar until cut-over [Assumption A12] | P1 |
| Online booking for agreed routine visits, any hour, from a phone, outside the time held for walk-ins | P4 |
| Automatic appointment reminders by text and email, with confirm and cancel | P2 |
| Vaccination due dates in the system, automatic reminders and an overdue follow-up list | P3 |
| Charges recorded at the visit, invoice at checkout, sent to Xero without retyping | P5 |
| Monthly revenue by service, clinic and vet, replacing personal spreadsheets | P6 (revenue part), Q5 |
| Load of active owners, pets, vaccination due dates and future appointments | P1 to P4 |

**Out (and why)**

| Item | Reason it waits |
|---|---|
| AI chatbot | Section 4: nothing for it to act on until online booking exists |
| Native mobile app | Owners book a few times a year; a phone-friendly booking page and text reminders meet the need without an app download |
| Clinical records and back-scanning of paper history | Largest change for vets; solves no named problem (Q1) |
| Profit or margin by service | Needs cost data nobody records yet |
| No-show deposits or fees | A policy choice for Dana; reminders first, then decide on the measured result |
| Live wait times or "vet is ready" texts for walk-ins (C1) | No named problem; walk-in owners wait at the clinic |
| Inventory, lab, pharmacy and insurance links | No named problem |

**Change C1 trade-off (PROPOSED).** Walk-ins go into the first release without anything else moving out, if the chosen product handles walk-ins and held time as standard (A16). What PawWell gives up: some online times, because vet time is held for walk-ins (starting near 30%); and front-desk effort to enter every walk-in at busy moments. If the product cannot hold time for walk-ins, walk-ins stay in, as Dana requires, and online booking moves to phase 2 rather than opening without a hold. The deadline holds either way.

**Why this order.** The deadline is fixed, so the first release buys what already exists and spends the effort on data, Xero and adoption. Schedule, walk-ins, reminders and invoicing go together because they share one record: a booked visit or a walk-in becomes a visit, then an invoiced visit, then a line in Dana's report. Walk-ins sit in the pilot slice with the schedule itself, because Dana wants them from day one. The room stop-gap goes first because it stops surgery clashes before anything else is ready.

**After the first release**
1. **Clinical records in one place:** vets chart in the system, paper cards retire, owners see their pet's vaccination history online.
2. **Profit view and smarter contact:** cost data for margin by service and clinic; a booking and questions assistant (section 4); a no-show policy if the target is missed.
3. **Connected care:** lab results, referral partners and insurance claims, if Dana's priorities call for them.

## 4. Technology ask

| Ask | Answer | Why |
|---|---|---|
| "AI in it" / a chatbot like the chains | **Not yet** | A chatbot can only book if a live online schedule exists, and can only answer well if the clinic's common questions are known. The first release produces both: the online booking system and a record of what owners ask and why bookings fail. Then an assistant can book, reschedule and answer routine questions out of hours, which targets the Monday phone load (P4). |
| AI that gives medical advice or triage | **No** | Clinical risk and liability for a small practice, and it solves no named problem. Sick-pet questions go to staff. Walk-in urgency is judged by staff, not software. |
| "An app" | **No, as a native app; yes, as a phone-friendly booking page** | Owners need to book and be reminded, not to install software. |

## 5. Success measures

| Measure | Baseline | Target | Proves problem solved |
|---|---|---|---|
| Surgery room double-bookings per month | "A few"; count in week 1 | Zero, every month after go-live | P1 |
| No-show rate, booked visits only (walk-ins excluded) | About 12%; recount in week 1, since the base is about 1,820 or 2,600 visits (Q15) | 7% or lower by the third month after go-live [Assumption: target to agree with Dana] | P2 |
| Share of pets due a vaccine whose owner was reminded before the due date | Measure in week 1 from a card sample | 100% reminded; return rate target set from the baseline | P3 |
| Share of bookings made online | 0% | 25% of eligible bookings by the third month after go-live (walk-ins are not eligible) | P4 |
| Visits invoiced in Xero the same day, booked and walk-in | Measure in week 1 (calendar visits compared with Xero) | 98% same day; zero visits uninvoiced at month-end | P5 |

P6 is proved at acceptance: Dana opens the monthly report and sees revenue by service, clinic and vet without asking anyone. P7 is proved at each clinic's go-live and checked monthly: every visit invoiced in Xero has a schedule entry, booked or walk-in.

## 6. Assumptions, risks, dependencies

| Type | Item | Impact if wrong or if it happens | Validate or mitigate | Owner |
|---|---|---|---|---|
| Assumption | A practice system fits the needs, including Xero (A11) and walk-ins with held time (A16) | Custom work grows; deadline at risk; without a hold, online booking moves to phase 2 | Shortlist and demo against FR-1 to FR-21 | Tech lead |
| Assumption | Clinical notes stay on paper in the first release (A1) | Scope roughly doubles | Q1 to Dana | Agency BA |
| Assumption | Walk-ins are mostly sick pets and routine drop-ins; emergencies are few (A17) | An urgent-first rule and a surgery override become first-release needs | Q11 to Dana | Agency BA |
| Assumption | "Day one" is each clinic's go-live day, not the Google Calendar stop-gap (A18) | Walk-ins must also go into the old calendars before cut-over | Confirm with Dana | Agency BA |
| Assumption | Held time for walk-ins starts near 30% of vet time per clinic (A20) | Walk-ins wait too long, or held time sits empty and online times run short | Q12, Q13; Dana and clinic leads reset the hold per clinic from their own walk-in data | Dana |
| Assumption | One Xero organization, clinic tag per invoice (A3) | Reports and invoice mapping change | Q3; read-only look at Xero | Agency BA |
| Assumption | Owners can be texted (A13) | Text reminders limited | Collect consent at booking and check-in; legal check of US texting rules | Dana |
| Risk | Staff in four clinics keep using old calendars | Clashes and missed invoices continue | One lead per clinic (Q10); old calendars made read-only at cut-over | Dana |
| Risk | Front desk skips entering walk-ins at busy moments (C1) | Walk-ins missing from the schedule; their visits go uninvoiced (P5) | Charges only against a schedule entry (FR-21); entry kept short (non-functional) | Clinic leads |
| Risk | New walk-in clients registered in a hurry create duplicate owners and pets (A21) | Duplicate reminders; broken vaccine history | Search for an existing owner by phone first (FR-20); clinic leads merge duplicates | Clinic leads |
| Risk | Paper card data is incomplete or slow to load | Reminders miss pets | Load active pets only; staff complete records at each visit | Clinic leads |
| Risk | Cut-over during a busy period | Errors at the front desk | One clinic first (Q2); go-live avoids known peaks | Agency BA, Dana |
| Dependency | Dana chooses and contracts the practice system | Nothing can be configured until then | Shortlist with recommendation | Dana |
| Dependency | Business texting registration with US carriers | Text reminders cannot go out | Start registration as soon as the system is chosen | Tech lead |
| Dependency | Admin access to Xero and Google Calendars | No integration or data load | Request at kickoff | Dana |
| Dependency | Dana and clinic leads set the walk-in hold per clinic (C1) | Online booking cannot open without it | Ask with the visit types and price list | Dana |

## 7. Requirements for the team

| ID | The system (or process) must | User | Problem |
|---|---|---|---|
| FR-1 | Show one schedule across all four clinics, viewable by clinic, vet and room, holding booked visits and walk-ins together (changed in v0.2) | Front desk, vets | P1, P4, P7 |
| FR-2 | Refuse any booking that puts the same surgery room or surgeon in two overlapping appointments | Front desk | P1 |
| FR-3 | Give each appointment type a default length and the resources it needs | Front desk | P1 |
| FR-4 | Let owners see open times and book agreed visit types at any hour from a phone browser | Pet owners | P4 |
| FR-5 | Limit online booking to visit types, clinics and notice periods PawWell sets, and never offer time held for walk-ins; surgery is never bookable online (changed in v0.2) | Pet owners, front desk | P4, P1, P7 |
| FR-6 | Show online bookings to the front desk at once and let staff move or cancel them | Front desk | P4 |
| FR-7 | Send each owner a reminder by text or email before an appointment, with confirm and cancel; a cancellation frees the slot | Pet owners | P2 |
| FR-8 | Record each no-show and report the rate by clinic and month, counting booked visits only (changed in v0.2) | Dana, front desk | P2 |
| FR-9 | Store each pet's vaccination due dates and update them when a vaccine is given | Front desk, vets | P3 |
| FR-10 | Remind owners before a vaccine is due and again if it is overdue and not booked | Pet owners | P3 |
| FR-11 | List overdue pets with no booking, per clinic, for phone follow-up | Front desk | P3 |
| FR-12 | Let vets or techs record services and products delivered before the owner leaves | Vets, techs | P5, P6 |
| FR-13 | Create the invoice from the visit record at checkout and pass it to Xero without retyping | Front desk, bookkeeper | P5 |
| FR-14 | List completed visits, booked or walk-in, with no invoice each day, per clinic (changed in v0.2) | Front desk, Dana | P5, P7 |
| FR-15 | Report revenue by service, clinic and vet for any month | Dana, vets | P6 |
| FR-16 | Load active owners, pets, vaccination due dates and future appointments before each clinic goes live | Front desk | P1 to P4 |
| FR-17 | Process: rooms are booked only in the new system; old calendars become read-only at cut-over | Front desk | P1 |
| FR-18 | Let the front desk add a walk-in to the shared schedule on arrival, from each clinic's go-live day, with pet, reason, arrival time and an urgent flag; show it at once in every clinic's view as waiting, then against the vet and room once seen (new) | Front desk, vets, walk-in owners | P7 |
| FR-19 | Hold vet time back from online booking for walk-ins, set per clinic, day and part of day by PawWell; staff may still book into held time (new) | Dana, front desk | P7, P4 |
| FR-20 | Register a new walk-in owner and pet at the desk with name, phone and pet name, after first searching for an existing owner by phone, and flag the record to complete at checkout (new) | Front desk | P7 |
| FR-21 | Accept charges and create an invoice only for a visit that is on the schedule, booked or walk-in (new) | Front desk, vets | P5, P7 |

**Data.** Owners and contact consent, pets with vaccination due dates, appointments and walk-ins (arrival time, reason, urgent or not, how the visit came in), time held for walk-ins per clinic, rooms and staff rosters, the price list, visits with charges, and invoices. PawWell owns all of it. Today it sits in four Google Calendars, paper cards, vet spreadsheets and Xero; walk-ins may not be recorded anywhere (Q12). After go-live the practice system holds the operational records and Xero stays the record for money.

**Integrations.** Xero: invoices (and payments, subject to Q4) flow from the practice system into Xero; Xero is the source of truth for accounting. Text and email: reminders flow out to owners; replies flow back. Google Calendar: one-time export of future appointments, then retired for clinic booking. Walk-ins add no new integration.

**Non-functional.** Roles: front desk books, adds walk-ins and invoices for its clinic; vets and techs see all clinics and record charges; Dana and the bookkeeper see reports; Dana sets the walk-in hold; owners see only their own pets and bookings. Devices: front-desk computers, a shared device per exam room [Assumption A15], owners on phones. Adding a walk-in takes under a minute at the desk [Assumption: to confirm with clinic leads]. Changes to appointments, walk-ins and invoices keep a record of who and when. Online booking available at all hours.

## 8. Handoff notes for agency-architect

- **Key flow to write:** owner books online, gets a reminder, attends, charges are recorded, invoice reaches Xero, revenue appears in Dana's report. **Add a walk-in branch (C1):** owner arrives, desk adds a walk-in, pet seen, then the same path from charges onward.
- **Suggested stories:** room clash refused (FR-2); routine online booking (FR-4, FR-5); reminder confirm or cancel (FR-7); vaccine due and overdue (FR-9 to FR-11); visit to Xero invoice (FR-12, FR-13); **walk-in added to the shared schedule (FR-18, FR-20), new in v0.2.**
- **Edge cases:** emergency surgery that must override a slot (more likely with walk-ins, Q11); a vet working at two clinics on the same day; one owner with several pets (one message, not five); a pet that has died (stop all reminders); an owner without consent to text; a Xero sync failure (FR-14 must catch it); a walk-in who leaves before being seen; a walk-in whose owner is already in the system under another phone number.
- **Tool selection** is the tech lead's call. Must-haves: room and surgeon locking, owner online booking, text reminders, vaccination recalls, Xero integration, multi-clinic support, data import, **walk-in entry in the schedule and time held back from online booking (C1)**.
- **Compliance to check:** Ohio veterinary record-keeping rules if records move in phase 2; US business texting rules and consent.
- **Register the dependencies in section 6 with agency-coordinator.**
- **Open decisions for the human BA:** confirm the buy-not-build choice, the first-release scope, the no-show target, and the C1 trade-off (online booking to phase 2 if the product cannot hold walk-in time).

**Change C1: stories and pack sections to revise (handover pack v0.1)**

| Pack item | What changes |
|---|---|
| Key flow, section 1 | Add the walk-in branch at step 1 and step 4 |
| ST-7 (one schedule) | Walk-ins appear in every view with their state (FR-1, FR-18) |
| ST-2 and ST-9 (online booking) | Online times exclude held time (FR-5, FR-19); ST-9 gains the hold setting |
| ST-5 (visit to Xero) | Answers the reviewer warning on walk-ins: a walk-in is a schedule entry, so FR-14 and FR-21 catch it |
| ST-10 (no-shows) | Walk-ins never count as no-shows (FR-8) |
| ST-11 (data load) | New walk-in clients arrive after the load; duplicate checks (FR-20) |
| ST-1 (surgery clash) | A walk-in needing same-day surgery passes the same room and surgeon check; OQ-1 gains weight |
| States, section 4 | New entry path: (new) to Waiting (walk-in) to Checked in; "Left before seen" as an end state |
| New stories | Walk-in added on arrival (FR-18, FR-20) in full; walk-in hold set per clinic (FR-19); charges only on a schedule entry (FR-21) |
| Traceability matrix | Add P7 and FR-18 to FR-21 |

## Change log

| Version | Change | Trigger |
|---|---|---|
| 0.1 | First draft from the brief | Brief received; non-interactive AI draft |
| 0.2 | Walk-ins in the first release: P7 added; FR-1, FR-5, FR-8 and FR-14 changed; FR-18 to FR-21 added; Q11 and Q12 enter the top 10 (Q8 and Q10 drop to the register); walk-in user, scope rows, trade-off, risks, measure notes and handoff flags added. Scope still PROPOSED | Change C1: Dana, "Walk-ins are about 30% of our visits, and they must be in the shared schedule from day one" |
