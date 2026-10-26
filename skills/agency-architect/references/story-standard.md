# Story standard

Shared by `agency-architect` (writing) and `agency-reviewer` (checking).

## Format

```
### ST-{n}: {short title}
As a {role}, I want {capability}, so that {business outcome}.
Traces to: FR-{n} · P-{n}        Priority: Must / Should / Could        Release: {1, 2 ...}

Acceptance criteria
1. Given {context}, when {action}, then {observable outcome}.
2. ...

Edge cases
- {situation} → {expected behaviour}

Rules: {business rules touched}        Data: {entities and fields, business terms}
UI: {notes or wireframe link}          Out of scope: {what this story does not do}
Open questions: {question} (owner)
```

## INVEST check

| Letter | Question | Fails when |
|---|---|---|
| Independent | Can it be built and released without another story in the same slice? | It only works once two other stories ship |
| Negotiable | Does it state the need, not the implementation? | It names buttons, tables or endpoints |
| Valuable | Does a named user get a business outcome? | The "so that" is technical ("so that data is stored") |
| Estimable | Could a developer size it? | Unknown rules, unknown integration behaviour |
| Small | Fits comfortably in one sprint? | It covers a whole flow |
| Testable | Can someone else verify every criterion? | Criteria use "fast", "easy", "correctly" |

## Acceptance criteria rules

- **One behaviour per criterion**, written as Given / When / Then.
- **Observable outcome**: something a tester can see, not an internal state.
- **Concrete values** where they matter: times, counts, limits, roles ("within 1 minute", "only the location manager").
- Happy path first, then one criterion per business rule, then the negative paths (what is refused, and what the user sees).
- No implementation: say what happens, not how it is built.

## Edge-case prompts

Run through these per story. Keep only the cases that are real for this client and could cost money, trust or data. Write the expected behaviour for each.

| Category | Ask |
|---|---|
| Conflict | Two people act on the same thing at once (same slot, same asset, same record) |
| State change after commitment | The thing becomes unavailable after it was promised (breakdown, maintenance, cancellation) |
| Partial or late | Partial delivery, partial return, late return, early return, no-show |
| Amendments | Change of date, quantity, address or person after confirmation |
| Money | Corrections after invoicing, credit notes, disputes, deposits, refunds, partial payment |
| Permissions | Who must not be able to do this; what they see when they try |
| Missing or bad data | Required field missing, duplicate customer, legacy data that does not fit |
| Outside systems | The integration is down, slow, or disagrees with us; which side wins |
| Field conditions | No signal, phone battery dead, gloves on, a photo that fails to upload |
| Evidence | What proof exists afterwards (timestamp, photo, signature, who) for a dispute |
| Time | Cut-off times, weekends and holidays, time zones, end of month |
| Notifications | The message does not arrive; the person does not act on it |

## Definition of Ready

A story can go to the team when:

- [ ] It traces to an FR-ID and a P-ID, and names a real user role
- [ ] It passes INVEST
- [ ] Every acceptance criterion is testable by someone who was not in the room
- [ ] The edge cases that could cost money, trust or data have expected behaviour
- [ ] Rules and data it touches are defined in the handover pack
- [ ] Integration behaviour, including failure, is specified where it touches one
- [ ] Assumptions it depends on are marked, owned, and not blocking (or the block is explicit)
- [ ] UI is described or wireframed where behaviour depends on it
- [ ] Open questions are listed with owners and do not block starting

## Definition of Done (proposal for the team to adapt)

- [ ] All acceptance criteria pass, demonstrated on a test environment
- [ ] Edge cases from the story behave as specified
- [ ] The team's quality checks pass (tests, lint, type checks, review)
- [ ] Audit trail and permissions behave as specified
- [ ] The client or product owner has accepted it

## Worked example (neutral domain)

### ST-3: Technician closes a job on site
As a field technician, I want to close a job from my phone with photos and the customer's signature, so that the office can invoice the same day.
Traces to: FR-4 · P-2 (late invoices)        Priority: Must        Release: 1

Acceptance criteria
1. Given a job assigned to me in status "In progress", when I add at least one photo and the customer's signature and tap Close, then the job becomes "Completed", the completion time is recorded, and it appears in the office's "Ready to invoice" list within 1 minute.
2. Given no signature, when I tap Close, then the job stays "In progress" and I see "Customer signature required".
3. Given a job assigned to someone else, when I open it, then I can view it but not close it.

Edge cases
- No signal on site → the closure is saved on the phone as "Pending sync" and sent automatically when back online; the office sees it only after sync.
- Customer refuses to sign → I choose "Customer refused" and add a note; the job closes as "Completed, disputed" and is flagged for the office.
- Job reassigned while I was offline → on sync the closure is rejected with a message, and the office is alerted.

Rules: only the assigned technician can close a job · Data: job status, completion time, photos, signature, technician
UI: wireframe "Close job" · Out of scope: invoice creation (ST-5) · Open questions: is a photo always required? (client ops lead)
