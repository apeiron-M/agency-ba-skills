# Discovery register: PawWell practice operations

**Client:** Dana Ortiz, founder and owner, PawWell Veterinary · **BA:** Agency BA (AI draft, awaiting human BA review) · **Last updated:** 2026-10-26 (change C1, walk-ins)
**Mode:** Proposal (change intake applied) · **Engagement type:** replacing tools the client already uses (Google Calendar, paper cards, spreadsheets) and integrating with one that stays (Xero). No existing custom system.

Non-interactive run: no question below has been sent. Each one carries the assumption the requirements use until Dana answers.

## 0. Intake

| Item | In the client's words | Restated |
|---|---|---|
| Problem | Double-booked surgery rooms, no-shows, missed vaccination reminders, jammed phones, late or missing invoices, no view of what makes money | Four clinics run on separate calendars, paper cards and retyping, so nothing connects a booking or a walk-in to a pet, a visit, an invoice or a report |
| Driver and deadline | "I want something live in four months." The big chains have chatbots | Competitive pressure from chains and lost revenue; a fixed go-live deadline set by Dana |
| Who is affected | Front desk, 22 vets, 30 techs, pet owners, Dana | Plus whoever keeps Xero (bookkeeper) [Assumption]. Walk-in owners are about 30% of visits (C1) |
| Today | Phone booking; per-clinic Google Calendar; room name typed in event title; paper vaccine cards checked monthly; invoices typed into Xero a day or two later; personal vet spreadsheets. "Walk-ins are about 30% of our visits" (C1) | How walk-ins are fitted in, and whether they are written down today, is unknown (Q12) |
| Fixed constraints | Xero stays. "Walk-ins must be in the shared schedule from day one" (C1) | Budget and compliance not stated. Walk-ins cannot wait for a later phase |
| Success | Not stated | Proposed in the requirements, section 5 |
| Technology asks | "An app", "AI in it", "chatbots" | Treated as requests, assessed in the requirements, section 4 |

**Clarity score: 53 / 100** at the brief. Change C1 adds one firm constraint and one volume figure but opens new gaps (what walk-ins come for, how they are fitted in today), so the score stays at 53.

## 1. Questions for the client

Ordered by how much the answer could change scope, biggest first. IDs stay stable; rows marked C1 are new. The requirements show the top 10; the rest are worked on their assumptions.

| Rank | # | Question | Why it matters | Decision it unblocks | Status | Assumption used until answered |
|---|---|---|---|---|---|---|
| 1 | Q1 | Do the paper record cards hold each pet's full medical history, or mainly vaccinations and contact details? | Moving full medical records is the largest possible piece of work and changes how 22 vets work | Whether clinical records are in the first release | draft | A1: cards hold full history; first release digitizes only owner, pet and vaccination due dates; vets keep clinical notes as today |
| 2 | Q11 (C1) | What usually brings a walk-in through the door: a sick or injured pet, an emergency, or a routine visit the owner did not book? | Decides whether walk-ins need an urgent-first rule and how often they push into surgery time | How the schedule orders and places walk-ins | draft | A17: mostly sick or injured pets plus some routine drop-ins; true emergencies are a small share and are seen first, as today |
| 3 | Q2 | When you say "live", which clinics and which staff need to be working the new way on that day? | Four clinics at once versus one clinic first changes rollout and risk | Rollout order and cut-over plan | draft | A2: all four clinics must be live by the deadline; one clinic goes first, the other three follow before the deadline |
| 4 | Q12 (C1) | How does each clinic fit walk-ins in today: in gaps between bookings, with a vet kept free, or by whoever is free? | Decides how much vet time the schedule must keep back from booking, and how many online times remain | Walk-in hold rule; online booking capacity | draft | A20: gaps and whoever is free; no time is formally held today. The first release holds a share of vet time per clinic, starting near 30%, set by Dana with the clinic leads |
| 5 | Q6 | Besides the room, what does a surgery booking need: which vet, a tech, equipment, pre-surgery steps, how long? | Defines what "no double-booking" must protect | Which resources the schedule must lock | draft | A6: room plus surgeon; each surgery type has a typical length |
| 6 | Q7 | Which visit types does the front desk always need to talk to the owner about before booking? | Sets what owners may book on their own | Online booking scope | draft | A7: checkups and vaccinations for existing patients can be booked online; new patients, sick visits, dental and surgery need staff |
| 7 | Q3 | Is Xero one organization for all four clinics, or one per clinic, and how are services coded in it today? | Revenue by clinic and service depends on how Xero is set up | How invoices map into Xero; whether P6 can be met from Xero alone | draft | A3: one Xero organization; clinic can be tagged on each invoice; services are not consistently coded |
| 8 | Q4 | How and when do owners pay today: at the desk on the day, by invoice later, or both? | If most pay later, the invoice timing problem is about sending, not creating | Whether payment taking is in scope | draft | A4: most owners pay at the desk by card on the day; some (surgery, payment plans) are invoiced later |
| 9 | Q9 | Do vets, techs or surgery rooms ever serve more than one clinic? | Cross-clinic staff change how the schedule must work | Whether one shared schedule must span clinics | draft | A9: some vets work at two clinics; rooms stay at their own clinic |
| 10 | Q5 | What do vets use their procedure spreadsheets for: pay, licensing, or their own tracking? | If vet pay depends on them, a per-vet report becomes a must-have | Whether a per-vet production report is in the first release | draft | A5: used for production-based pay reviews; first release replaces them with a per-vet report |
| 11 | Q13 (C1) | Do walk-ins cluster on certain days, hours or clinics, such as Monday mornings? | A flat hold wastes vet time at quiet hours and runs short at peaks | Whether the hold varies by clinic, day and part of day | draft | A22: walk-ins peak on Monday mornings and after weekends; the hold can be set per clinic, day and part of day |
| 12 | Q14 (C1) | About how many walk-ins are owners or pets the clinic has never seen before? | New clients are not in the loaded data, so the desk must register them on the spot | Quick registration at the desk | draft | A21: a minority of walk-ins; the desk registers owner name, phone and pet name on arrival and completes the record at checkout |
| 13 | Q8 | About how many active pets and owners do the four clinics have, and how many cards have a mobile number or email? | Sets migration effort and how many owners reminders can reach | Migration approach; reminder reach | draft | A8: roughly 8,000 to 12,000 active pets, most with a phone number, few with email |
| 14 | Q15 (C1) | Does the figure of about 2,600 appointments a month include walk-ins? | Changes the no-show baseline and the volume the schedule must carry | No-show baseline (P2); capacity sizing | draft | A19: yes. About 780 walk-ins and 1,820 booked visits a month; the 12% no-show rate applies to booked visits only |
| 15 | Q10 | Who at each clinic can lead the change and train the others? | Adoption across four sites is the biggest delivery risk | Rollout and training plan | draft | A10: Dana names one lead per clinic, usually a senior front-desk person |

## 2. Assumptions

| ID | Assumption | Basis | Impact if wrong | Validate how, with whom | Status |
|---|---|---|---|---|---|
| A1 to A10 | As in section 1 | Brief, and common practice in small multi-site veterinary groups | See section 1 | Send Q1 to Q10 to Dana | open |
| A11 | Cloud veterinary practice management products exist that cover scheduling with room resources, online booking, text and email reminders, vaccination recalls and a Xero integration | Mature product category; several products advertise Xero links | If none fits, custom work grows sharply and the deadline is at risk | Tech lead shortlists and demos against the requirements | open |
| A12 | The Google Calendars are on a Google Workspace business account, not personal accounts | Four clinics share staff | The interim room-resource fix is not available | Ask Dana or her IT contact | open |
| A13 | Owners have agreed, or can be asked, to receive text reminders | Phone numbers are already collected | Text reminders stay limited until consent is gathered | Check with Dana and legal counsel (US texting rules) | open |
| A14 | The front desk uses a price list for services today | Invoices are typed into Xero with amounts | A price list must be built before go-live | Ask Dana | open |
| A15 | Front desks have computers with internet; exam rooms have a shared computer or tablet | Typical clinic setup | Recording charges at the visit needs devices | Site check with clinic leads | open |
| A16 (C1) | The chosen product lets the front desk add a walk-in to the shared schedule and keep vet time back from online booking | Common in veterinary practice products; not yet checked | Gap work in the pilot slice; the fallback trade in section 5 applies | Add both to the product demo must-haves | open |
| A17 (C1) | As Q11 | Typical walk-in mix in general practice clinics | An emergency-heavy mix needs a triage rule and a surgery override (OQ-1 in the handover) | Q11 to Dana | open |
| A18 (C1) | "Day one" means each clinic's own go-live day, starting with the pilot clinic. "In the shared schedule" means each walk-in shows at its clinic, against the vet and room seeing it, visible from all four clinics, from arrival to checkout | Dana's words; the shared schedule is FR-1 | If "day one" also covers the Google Calendar stop-gap, walk-ins must be entered in the old calendars before cut-over too | Confirm with Dana when Q11 to Q15 are sent | open |
| A19 (C1) | As Q15 | Brief says "appointments"; Dana now says "visits" | The no-show baseline may be about 310 a month, not about 220 | Q15; recount in week 1 measurement | open |
| A20 (C1) | As Q12 | No formal hold is mentioned in the brief | If a vet is already kept free, the hold is simpler and online capacity is clearer | Q12 to Dana and clinic leads | open |
| A21 (C1) | As Q14 | Most clinic walk-ins are existing clients | Many new walk-in clients mean more desk time and more duplicate records | Q14; check against the data load | open |
| A22 (C1) | As Q13 | Dana named Monday mornings as the phone peak | A flat hold leaves walk-ins waiting at peaks | Q13; each clinic's own walk-in data after go-live | open |

## 3. Named problems

| ID | Problem | Evidence | Likely cause | Users affected |
|---|---|---|---|---|
| P1 | Surgery rooms are double-booked and surgeries get pushed | "A few times a month"; 8 surgery rooms across 4 clinics | Rooms are free text in event titles in four separate calendars; nothing blocks a clash | Vets, techs, front desk, pet owners |
| P2 | About 12% of appointments are no-shows | About 310 of 2,600 a month, or about 220 of 1,820 if the 2,600 includes walk-ins (Q15, A19); no reminders are sent | No contact data or reminder process tied to appointments | Front desk, vets, Dana (lost revenue) |
| P3 | Vaccination reminders are missed and those pets do not return | Happens "when the clinic is busy"; volume not measured | Due dates live on paper; reminders depend on a manual monthly call round | Pet owners, front desk, Dana |
| P4 | Owners cannot see availability or book outside office hours; phones jammed on Monday mornings | Named by Dana; call volume not measured | Phone is the only booking channel; only staff can see availability | Pet owners, front desk |
| P5 | Invoices go out late and some visits are never invoiced | Often typed "a day or two later"; missed share not measured | Manual retyping into Xero; no link between a visit and an invoice | Front desk, bookkeeper, Dana |
| P6 | Dana cannot see which services or clinics make money | Named by Dana | Services delivered are not recorded in one structured place; vet spreadsheets are private | Dana |
| P7 (C1) | Walk-ins, about 30% of visits (about 780 a month), are not planned for: no one sees walk-in load across clinics, and booked time competes with it | Dana, change C1; she made it a day-one constraint | Walk-ins are handled ad hoc per clinic; no time is held for them (A20); a visit with no booking has no record tying it to an invoice [Assumption: part of P5's missed invoices are walk-ins] | Front desk, vets, walk-in owners, Dana |

Shared root cause: there is no single system of record for appointments, walk-ins, pets and visits. P1, P2, P4 and P7 come from the schedule; P2 and P3 from missing owner and pet data; P5 and P6 from the visit-to-invoice hand-off, which walk-ins (P7) pass through too.

## 4. Change log (new information)

| ID | Date | Source | New information | Impact class | What changed |
|---|---|---|---|---|---|
| C0 | 2026-10-26 | Brief (brief/brief.md) | Initial brief | Scope | Register created; requirements v0.1 drafted |
| C1 | 2026-10-26 | Dana, relayed by the BA | "Walk-ins are about 30% of our visits, and they must be in the shared schedule from day one." | Changes scope (in, first release); changes requirements and stories; new constraint; new assumptions and risks | P7, Q11 to Q15, A16 to A22 added; P2 evidence qualified; requirements v0.2; delta in section 5 |

## 5. Change C1: walk-ins in the shared schedule from day one

**Restated.** About 30% of PawWell's visits (about 780 a month, A19) arrive without a booking. Dana requires every one of them to appear in the one shared schedule from the day each clinic goes live, not in a later phase.

**Understanding to confirm with Dana** (non-interactive run, not confirmed): walk-ins go in the same schedule as booked visits, at their clinic, against the vet and room seeing them, visible from all four clinics (A18).

**Delta (PROPOSED, for BA confirmation)**

| | Item |
|---|---|
| Moves in (first release, pilot slice) | Walk-in entry in the shared schedule (FR-18); vet time held back from online booking for walk-ins (FR-19); quick registration of new walk-in clients (FR-20); charges accepted only against a schedule entry (FR-21) |
| Changes | FR-1 (schedule includes walk-ins); FR-5 (online times exclude held time); FR-8 (no-show rate counts booked visits only); FR-14 (uninvoiced list includes walk-ins); product must-haves gain walk-in entry and held time |
| Moves out | Nothing, if the product handles walk-ins as standard (A16). Stated as out to bound scope: live wait times or "vet is ready" texts for walk-in owners (no named problem) |
| Stays | Deadline, buy-not-build, Xero, every other in and out item, technology ask answers, number of success measures |
| Client gives up | Some online booking times (held for walk-ins, starting near 30% of vet time); front-desk effort to enter every walk-in at busy moments; a walk-in cannot be charged until it is on the schedule |
| If A16 fails | Walk-ins stay in, as Dana requires. Proposed trade: online booking (FR-4 to FR-6, FR-19) moves to phase 2 rather than opening without a hold, because unheld online booking would fill the time walk-ins need. This gives up part of P4 in the first release |

Deadline held: the walk-in work lands in the pilot slice, where the schedule is set up anyway.
