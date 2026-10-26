# Example: a simulated engagement

An end-to-end run of the pipeline on an invented client (PawWell Veterinary, four clinics), produced by `evals/simulate.py` with no human input. Each stage read the files the previous one wrote.

| Step | Stage | Wrote |
|---|---|---|
| 1 | Discovery and scope | `docs/discovery/`, `docs/requirements/` |
| 2 | Handover | `docs/specs/pawwell-handover.md` |
| 3 | Review | `docs/reviews/` |
| 4 | Change intake: "walk-ins are 30% of visits and must be in the schedule from day one" | updated discovery and requirements, flagged the stories to revise |
| 5 | Coordination | `docs/coordination/pawwell-dependencies.md`, readiness check for the presentation |

Every stage also appended to `logs/ai-log.md`. In a real engagement the analyst answers the questions, confirms the scope, and trims the documents into the client proposal.
