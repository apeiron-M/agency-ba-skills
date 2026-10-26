# {Initiative}: developer handover pack

Copy to `docs/specs/{initiative}-handover.md` (or the repo's equivalent). Written for the delivery team: developers, QA, designer, tech lead. Precise and testable; no sales language.

**Version:** {n} · **Status:** draft / reviewed / handed over · **BA:** {name} · **Tech lead:** {name or TBD} · **Stack mode:** agnostic / aware · **Requirements:** {link}

## 1. Summary
What this release does, for whom, and the business outcome, in three sentences. Link to the requirements and the scope decision.

## 2. Users and roles
| Role | Uses it to | Can | Cannot |
|---|---|---|---|

## 3. Key flow
Numbered steps: actor, action, system or manual, what it replaces today, outside system touched. Diagram below (Mermaid or image).

## 4. User stories
Proposal mode: 3 to 5 fully worked stories, then a one-line list of the rest. Delivery mode: story map, then every story. Format: `story-standard.md`.

## 5. Business rules and states
State model per core entity (states, transitions, who triggers, what blocks). Cross-entity rules, numbered (BR-1 ...), referenced from stories.

## 6. Conceptual data model
| Entity | Key attributes (business terms) | Related to | Source of truth |
|---|---|---|---|

## 7. Integrations
| System | Direction | Trigger | Data | Timing | Source of truth | On failure | Limits |
|---|---|---|---|---|---|---|---|

## 8. Migration and cutover
Where today's data lives, what moves, who cleans it, when the switch happens, what runs in parallel.

## 9. Non-functional needs
Permissions, devices and connectivity per role, audit trail, notifications, performance and availability (business terms), data protection, accessibility, reporting.

## 10. Release slicing and order
| Slice | Stories | Usable on its own because | Tests which assumption | Depends on |
|---|---|---|---|---|

## 11. Decisions for the tech lead (agnostic) or stack mapping (aware)
| Decision or story | Driven by | Constraint | Options or mapping |
|---|---|---|---|

## 12. What the team needs from the client
Access, data exports, people and their availability, decisions. Each registered with `agency-coordinator`.

## 13. Open questions and assumptions
| Item | Blocks which story | Owner | Due |
|---|---|---|---|

## 14. Readiness
Result of the `agency-reviewer` readiness check, and the Definition of Done the team agreed.

## 15. Walkthrough agenda
Key flow (5 min) → each story with criteria and edge cases → open questions → tech-lead decisions → what we need from the client.

## Change log
| Version | Date | Change | Trigger |
|---|---|---|---|
