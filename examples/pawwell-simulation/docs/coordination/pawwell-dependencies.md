# Dependency register: PawWell practice operations

**Created:** 2026-11-02 · **Last updated:** 2026-11-02 · **Owner:** [EL] engagement lead (name needed, K1)
**Next hard date:** 2026-11-05 (Thursday), client presentation to Dana Ortiz
**Sources:** brief/brief.md; docs/discovery/pawwell-discovery.md (C1); docs/requirements/pawwell-requirements.md v0.2, section 6; docs/specs/pawwell-handover.md v0.1, sections 7 to 9; docs/reviews/pawwell-handover-readiness-review.md; logs/ai-log.md

Non-interactive run: nothing in this register has been confirmed with the owners. Every date not set by an event in the sources is marked [Assumption].

## Coordinator assumptions (could not ask)

| ID | Assumption | Question for the human | Impact if wrong |
|---|---|---|---|
| K1 | Only Dana Ortiz is named in any document. Agency owners are shown as roles: [EL] engagement lead (the person running this register), [BA] agency BA, [TL] tech lead, [AR] agency reviewer. [EL] holds every [BA] and [TL] item until names exist | Who are the agency BA and tech lead, and who presents on 2026-11-05? | Items have no real owner, so nobody acts on them |
| K2 | The 2026-11-05 session is the proposal presentation: problems, proposed first-release scope, buy-not-build, answers to the technology ask, the walk-in (C1) trade-off, and the open questions. It is not a developer handover | What is the purpose and expected outcome of the session (inform, decide, sign)? | If Dana expects to sign scope or see a product, D2 and D3 become hard blockers |
| K3 | If Dana agrees the direction on 2026-11-05, kickoff is Monday 2026-11-16. Delivery dates are counted from it | When does Dana expect to start, and from which date is "live in four months" counted? | All dates in table B move |
| K4 | Material goes to Dana as a pre-read by end of day 2026-11-04 | Does Dana want material in advance? | Pre-read deadline moves |
| K5 | Thanksgiving (2026-11-26 and 27) is non-working for both sides | None | Product decision date slips |

## A. Needed for the presentation on 2026-11-05

| ID | What is needed | From (party) | Owner (person) | Needed by | Status | Last update | Escalation trigger |
|---|---|---|---|---|---|---|---|
| D1 | Agency BA and tech lead named; presenters for 2026-11-05 assigned | agency | [EL] | 2026-11-02 | BLOCKED | 2026-10-26: handover pack header "Tech lead: TBD"; reviewer warning, no named tech lead | Not named by 17:00 ET 2026-11-02: [EL] presents alone and D3 is descoped |
| D2 | Human BA confirms proposed scope: buy-not-build, first-release in/out list, no-show target (7%), C1 trade-off (online booking to phase 2 if the product cannot hold walk-in time), ST-13 report visibility conflict, P3 return target. Review blocker 1 | agency | [BA] | 2026-11-03, noon | AT_RISK | 2026-10-26: requirements v0.2 "proposed"; review R1 open | No decision by noon 2026-11-03: present scope as "proposed, for discussion" and say so on the first slide |
| D3 | Short product check: 2 or 3 veterinary practice systems checked on paper against the must-haves (multi-clinic, room and surgeon locking, online booking, texts, vaccine recalls, Xero, data import, walk-in entry, time held for walk-ins). Tests A11 and A16 | agency | [TL] | 2026-11-04, noon | BLOCKED | 2026-10-26: no tech lead; A11 and A16 open | No tech lead by 2026-11-03: present buy-not-build as a category recommendation, with product demos as the next step and the C1 fallback stated |
| D4 | Client-facing proposal (deck or 3-page summary) built from requirements v0.2: problems, proposed scope, technology ask answers, C1 trade-off, success measures, open questions with the assumptions used. No internal "AI draft" labels | agency | [BA] | 2026-11-04, 17:00 ET (pre-read, K4) | OPEN | 2026-11-02: not started; only internal drafts exist | Not in review by noon 2026-11-04: send the agenda and questions only, present from the draft |
| D5 | Top client questions sent to Dana before the session: Q1, Q11, Q2, Q12, Q6, plus the go-live date (Q16 below) and the stop-gap check (A12) | agency | [BA] drafts, [EL] sends | 2026-11-03 | OPEN | 2026-10-26: all 15 questions "draft", none sent | Not sent by 17:00 ET 2026-11-03: put them on the agenda as live questions |
| D6 | Dana's answers to the D5 questions (in writing or in the session) | client | Dana Ortiz | 2026-11-05 (in session) | OPEN | 2026-11-02: not yet asked | No answer at the session: assumptions A1, A17, A2, A20, A6 stand and are shown on the slides |
| D7 | Session logistics: time, venue or link, PawWell attendees (clinic leads? bookkeeper?), agenda, who presents which part | agency and client | [EL]; Dana Ortiz confirms attendees | 2026-11-03 | OPEN | 2026-11-02: no logistics in any document | Not confirmed by 2026-11-03 EOD: [EL] phones Dana's office |
| D8 | Client challenge rehearsal: agency-reviewer plays Dana against the proposal (deadline, "AI in it", "an app", walk-ins) | agency | [AR] with [BA] | 2026-11-04 | OPEN | 2026-11-02: not scheduled | Not done by 2026-11-04 EOD: [EL] runs a 20-minute dry run on the morning of 2026-11-05 |
| D9 | Handover pack fixes: 7 review blockers plus C1 revisions (requirements section 8) | agency | [BA] for blocker 1; architect (name needed) for the rest | Before developer handover, date set at kickoff | OPEN | 2026-10-26: review verdict NOT READY | Not on the critical path for 2026-11-05 under K2. Re-date at kickoff |

## B. Needed for delivery (dates counted from kickoff, K3)

| ID | What is needed | From (party) | Owner (person) | Needed by | Status | Last update | Escalation trigger |
|---|---|---|---|---|---|---|---|
| D10 | Go-live date confirmed, and which clinics must be live on it (Q2, Q16) | client | Dana Ortiz | 2026-11-05 | OPEN | 2026-10-26: "four months" with no start date | Unanswered at the session: [EL] asks in the follow-up email the same day |
| D11 | Google Workspace business account confirmed for the room stop-gap (A12) | client | Dana Ortiz (or her IT contact, name needed) | 2026-11-12 | OPEN | 2026-10-26: A12 open | 2 business days before: nudge; past due: stop-gap dropped from slice 0 |
| D12 | One lead per clinic named (Q10); pilot clinic chosen | client | Dana Ortiz | 2026-11-16 [Assumption] | OPEN | 2026-10-26: Q10 not sent | Not named at kickoff: rollout plan cannot start; escalate to Dana |
| D13 | Admin access to Xero and the four Google Calendars | client | Dana Ortiz | 2026-11-16 [Assumption] | OPEN | 2026-10-26: "request at kickoff" | 3 business days after kickoff with no access: urgent |
| D14 | Bookkeeper named; Xero contact matching and correction route (OQ-9, OQ-10) | client | Dana Ortiz names; bookkeeper answers | 2026-11-20 [Assumption] | OPEN | 2026-10-26: bookkeeper only assumed to exist | 2 business days before: nudge |
| D15 | Answers to remaining questions (Q3 to Q5, Q7 to Q9, Q13 to Q15) and OQ-1 to OQ-13 | client | Dana Ortiz | 2026-11-20 [Assumption] | OPEN | 2026-10-26: none sent | 2 business days before: nudge; OQ-1 (emergency override) chased first, clinical risk |
| D16 | Product demos run against the handover pack criteria; shortlist with recommendation | agency | [TL] | 2026-11-20 [Assumption] | OPEN | 2026-10-26: A11, A16 open | Shortlist late: D17 slips and go-live is at risk; escalate to [EL] |
| D17 | Practice system chosen and contracted | client | Dana Ortiz | 2026-11-25 [Assumption] | OPEN | 2026-10-26: no shortlist yet | 2 business days before: nudge; past due: escalate with go-live impact |
| D18 | US carrier texting registration started (long lead time, critical path) | vendor | [TL] | 2026-12-01 [Assumption: 2 business days after D17] | OPEN | 2026-10-26: not started | Not started 2 business days after D17: escalate |
| D19 | Legal check of US texting consent (A13, OQ-13) | client | Dana Ortiz (counsel, name needed) | 2026-12-01 [Assumption] | OPEN | 2026-10-26: not requested | 3 days before: nudge; past due: text reminders limited at the pilot |
| D20 | Approved visit types with lengths, price list with revenue categories, vaccine intervals, reminder wording, walk-in hold per clinic | client | Dana Ortiz with clinic leads (D12) | 2026-12-04 [Assumption] | OPEN | 2026-10-26: not requested | 3 days before: nudge; past due: online booking cannot open (FR-19) |
| D21 | Front-desk time to clean card data; site check of desk and exam-room devices (A15) | client | Clinic leads (D12) | 2026-12-04 [Assumption] | OPEN | 2026-10-26: not requested | No dates agreed by 2026-11-20: escalate to Dana |

**Status:** OPEN (registered) · IN_PROGRESS (owner working on it) · BLOCKED (needs intervention) · AT_RISK (unlikely to make the date) · DELIVERED (done and verified, note what confirmed it) · CANCELLED (no longer needed, note why)

## New client question raised by this register

| # | Question | Why it matters | Assumption used until answered |
|---|---|---|---|
| Q16 | On what date must the first release be live, and from which date are the four months counted? | Every delivery date depends on it; "four months" has no start date in the brief | Four months from kickoff (K3), so about mid-March 2027 |

## Readiness: client presentation · 2026-11-05 (checked 2026-11-02)

**Verdict: NOT READY today. Can be ready if D1, D2 and D4 land by 2026-11-04.** Every item was last updated 2026-10-26, five business days ago.

Ready: problems P1 to P7 with evidence; answers to the technology ask; proposed scope and the C1 trade-off (in draft); ranked questions with working assumptions.
At risk: D2 scope confirmation, AT_RISK → mitigation: present as "proposed, for discussion". D4 client material, OPEN → mitigation: send agenda and questions as the pre-read. D5 to D8, OPEN → mitigation: live questions in the session; dry run on the morning.
Blocked: D1 names, owned by [EL] → action: decide today. D3 product check, owned by [TL] (unnamed) → action: descope to a category recommendation with demos as the next step.
Not needed: D9 handover pack (NOT READY, 7 blockers) under K2. Do not show it to Dana.

Session prep
- Deliverables final and sent: no. Only internal AI drafts exist (D4).
- Open questions and assumptions: 15 drafted, 0 sent. Top five plus Q16 and A12 go out by 2026-11-03 (D5).
- Rehearsals: client challenge not done (D8). Developer walkthrough not needed for this session.
- Likely new information: answers to Q1 (full records on cards), Q11 (emergency-heavy walk-ins) and Q2 (all clinics on one day) would each change scope. The BA should prepare the flex for each before the session.
- Logistics: unknown (D7).

## Drafts for the human to review and send

**Internal, urgent (to the agency BA once named, or [EL] self-check)**
Subject: Needed by 2026-11-04: PawWell proposal for Dana

    Hi {BA name},
    The PawWell proposal for Dana's presentation on Thursday 2026-11-05 is not ready. Three things are needed:
    1. By noon Tuesday 2026-11-03: confirm buy-not-build, the first-release scope, the 7% no-show target and the walk-in trade-off (review blocker 1).
    2. By 17:00 Wednesday 2026-11-04: a client-facing summary built from requirements v0.2, to send to Dana as a pre-read.
    3. By Wednesday: a 30-minute challenge rehearsal.
    If any of these is blocked, can we talk today so we have a plan B?
    Thanks,
    {name}

**Client-facing, questions before the session (to Dana Ortiz)**
Subject: PawWell: 6 questions before Thursday

    Hi Dana,
    Before we meet on Thursday 2026-11-05, these answers would change what we propose:
    1. Do the paper record cards hold each pet's full medical history, or mainly vaccinations and contact details?
    2. What usually brings a walk-in through the door: a sick or injured pet, an emergency, or a routine visit?
    3. When you say "live", which clinics need to be working the new way on that day, and what date are you counting the four months to?
    4. How does each clinic fit walk-ins in today: in gaps, with a vet kept free, or by whoever is free?
    5. Besides the room, what does a surgery booking need: which vet, a tech, equipment, how long?
    6. Are your clinic Google Calendars on a Google Workspace business account?
    Short answers are fine, and we can also go through them together on Thursday. Until then we are working with these assumptions: clinical notes stay on paper in the first release; true emergencies are few and are seen first, as today; one clinic goes live first and all four are live by the deadline; about 30% of vet time is kept for walk-ins; a surgery booking needs the room and the surgeon. We mark them clearly in what we show you so we can adjust.
    Could you also confirm who from PawWell will join, and whether in person or by video suits you best?
    Best,
    {name}

## Change log

| Date | Change | By |
|---|---|---|
| 2026-11-02 | Register created from repo documents (D1 to D21); assumptions K1 to K5 and question Q16 recorded; readiness check for 2026-11-05 run; two drafts added, not sent | agency-coordinator (AI draft for human review) |
