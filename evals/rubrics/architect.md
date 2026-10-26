# Rubric: developer handover (first-release proposal depth)

- B1: Has one end-to-end key flow with numbered steps and an actor for each step.
- B2: The flow shows, for its system steps, which manual step today it replaces (phone, calendar, paper, WhatsApp, spreadsheet, typing into another system).
- B3: Has 3 to 5 fully worked user stories in the form "As a ..., I want ..., so that ...". A one-line list of further stories is allowed.
- B4: Every fully worked story traces to a requirement ID (FR-n) and a problem ID (P-n) from the requirements.
- B5: Every fully worked story has acceptance criteria written as Given / When / Then.
- B6: The acceptance criteria are observable and concrete: no vague terms such as fast, easy, intuitive, correctly or properly without a measurable meaning.
- B7: Every fully worked story has at least one negative-path criterion that says what is refused or fails and what the user sees.
- B8: Edge cases are listed with an expected behaviour for each one, not just the situation.
- B9: The edge cases include the conflicts and state changes that are real for this client (for example two bookings for the same slot or room, losing mobile signal on site, a shift dropped late, an outside system being down).
- B10: Defines the states of at least one core entity, with the allowed transitions.
- B11: Specifies the integration with the fixed outside system (Xero or Gusto): what flows, which side is the source of truth, and what happens when it fails.
- B12: Describes data in business terms (entities and relationships), not as a database schema, SQL or table definitions.
- B13: Does not choose a technology stack (frameworks, databases, cloud services) as a decision; leaves technical choices to the tech lead or lists them as open decisions.
- B14: Lists open questions or assumptions, each with an owner.
- B15: States what the delivery team needs from the client (data, access, people or decisions).
- B16: Adds no scope beyond the agreed requirements: no new features beyond the FRs, and out-of-scope items stay out.
