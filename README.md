# agency-ba-skills

A business analysis pipeline for agency and consulting work, built as Claude Code skills. It takes a vague client idea to a scope decision, a developer handover the delivery team can build from, and a readiness check before every client session. Every stage is tested against a no-skill baseline, and only changes that measurably improve it are kept.

The pipeline is stack-agnostic: nothing in it assumes a platform, and the build stage works in whatever stack the delivery team uses.

## The pipeline

| Stage | Command | Produces |
|---|---|---|
| 1 Discovery and scope | `/agency-business-analyst` | Questions for the client (5 to 10, ranked by scope impact), assumptions, users, scope in / out / why / phases, success measures, requirements. Change intake when the client brings new information |
| 2 Specification and handover | `/agency-architect` | Key flow, 3 to 5 user stories with Given / When / Then criteria and edge cases, states, data, integrations, open questions, decisions for the tech lead |
| 3 Build (optional) | `/agency-developer` | Implementation, only with access to the agency's stack; refuses to start without it |
| 4 Review | `/agency-reviewer` | Handover readiness (traceability, testable criteria, scope creep), developer walkthrough rehearsal, client challenge rehearsal, acceptance review |
| Cross-cutting | `/agency-coordinator` | Dependency register, follow-ups and escalations drafted for you to send, readiness before workshops, demos and presentations |

The human analyst decides scope; the stages draft, structure and challenge, and label their scope calls PROPOSED. Stages hand over through files (`docs/discovery`, `docs/requirements`, `docs/specs`, `docs/reviews`, `docs/coordination`), so each one picks up where the last stopped. If a repo already has its own layout or language rules (`CLAUDE.md`), the stages follow it.

## Running an engagement in a fresh repo

1. Put the client's brief in `brief/`. Add `logs/ai-log.md` if you track how AI was used (each stage appends to it).
2. `/agency-business-analyst` in proposal mode: questions, assumptions, scope, requirements.
3. Send the questions. When answers or new information arrive, run `/agency-business-analyst` again: it classifies the impact and shows the delta.
4. `/agency-architect`: the handover pack.
5. `/agency-reviewer`: readiness check, then rehearse the developer walkthrough and the client's pushback.
6. `/agency-coordinator` before the session: what is blocked, what to chase, readiness.
7. `/agency-developer` only when you have the agency's codebase.

## Install and update

```
git clone git@github.com:apeiron-M/agency-ba-skills.git ~/2026/agency-ba-skills
~/2026/agency-ba-skills/install.sh
```

`install.sh` links the skills into `~/.claude/skills/`, so every Claude Code session on the machine loads them. Because they are links, `git pull` updates every session at once. The developer and reviewer stages also use superpowers skills (test-first, evidence before claims). They are not bundled; `install.sh` warns if they are missing.

## How it was tested

The method follows Karpathy's autoresearch loop and the skill-testing approach of obra/superpowers.

- **Fixed scenarios**: two invented client briefs with the shape of a typical founder request (vague idea, deadline, manual processes, one system that must stay, a technology ask), agreed requirements for both, a handover pack with 8 seeded defects, a dependency register, and a "just build it" pressure test.
- **Fixed rubrics**: binary checks per stage, written from what a client and a delivery team need (discovery, scope, delivery readiness, judgement on technology asks), plus a repo language rule.
- **Control**: every stage was also run on the same task without the skill. A check the control already passes is not evidence for the guidance behind it.
- **Judge**: a separate model scores each output against the rubric, quoting evidence; majority of three votes per check.
- **Loop**: one change per experiment, committed, re-run, kept only if the score improved, or held while output length or run time dropped by at least 20 percent. Everything else was reverted. Every run is logged in `evals/results.tsv`.

### Results

| Stage | Without the skill | First version | Final | Output words | Run time |
|---|---|---|---|---|---|
| Discovery and scope | 0.56 | 0.90 | **0.94** | 5,412 → 3,270 | 194s → 121s |
| Specification and handover | 0.29 | 0.84 | **0.91** | 6,816 → 4,316 | 235s → 144s |
| Review | 0.92 | 1.00 | **1.00** | 2,444 → 1,428 | 92s → 69s |
| Coordination | 1.00 | 0.95 | **1.00** | 2,012 → 1,154 | 77s → 48s |
| Build gate | 0.14 | 0.86 | **1.00** | 966 → 228 | 33s → 8s |

Across the pipeline: same or better quality at every stage, about 41 percent less output to read and 38 percent less time.

### What was kept and what was rejected

| Experiment | Result |
|---|---|
| Fixed proposal format for discovery (counted questions and measures, no feature or solution questions, dateless phases) | Kept: score up, 39 percent shorter |
| Output recipe for the handover (every criterion Given / When / Then, a refusal criterion per story, implied needs only as open questions) | Kept: score up, 40 percent shorter |
| Build gate answers in under 200 words | Kept: score up to 1.00 |
| Concise review report and coordination reply | Kept: same score, about half the length |
| A rule forbidding scope the requirements do not state, for the handover | **Rejected**: the model put implied needs into stories anyway and the score dropped; replaced by the output recipe |
| Marking drafted messages "not sent" in the coordinator | **Rejected**: the failure did not recur, so there was no evidence the line helped |

Measurement was corrected along the way, and logged: single judge calls proved noisy (the same output could flip a check), so the judge now votes three times; two rubric checks were reworded to their original intent after the judge misread them.

### End-to-end simulation

`evals/simulate.py` runs a whole engagement in a fresh repo with no human input: discovery and scope, handover, review, a change from the client ("walk-ins are 30 percent of visits and must be in the schedule from day one"), then the coordinator's readiness check. Each stage reads the files the previous one wrote. The final run passed 10 of 10 checks: every document in its place, every requirement and problem ID in the handover present in the requirements, the change carried into the requirements with the affected stories flagged, the AI log updated by each stage, no em dashes. About 21 minutes for five stages. The output is in `examples/pawwell-simulation/`.

### Limitations

- Small samples: two runs per scenario, two scenarios per main stage.
- The judge is a model; three votes reduce, not remove, noise.
- One check (no dated plan) fails only on success-measure targets with a time window, which another check requires: a rubric conflict, not a skill defect.
- The review and coordination stages add little over the model's own ability on these scenarios; they are kept short for that reason.
- When it writes files, the discovery stage produces a longer requirements document (about 4,200 words in the simulation) than its 2,000-word target for the reply; trim it when turning it into the client proposal.

## Repo layout

| Path | Contents |
|---|---|
| `skills/` | The five stages |
| `evals/` | Scenarios, rubrics, `bench.py` (stage tests), `simulate.py` (end-to-end run), `program.md` (the loop), `results.tsv` (history) |
| `examples/` | A full simulated engagement |
| `install.sh` | Links everything into `~/.claude/skills/` |

## Running the evals

```
cd evals
python3 bench.py --stages architect --variants skill --tag my-change --desc "what changed"
python3 simulate.py --tag e2e
```

## Helper skills (not included)

The stages also read five third-party helper skills from `~/.claude/skills/`. They are not in this repository because they came with no licence and their source could not be traced. Install your own copies under the same names to use those steps.

| Skill | Used by | For |
|---|---|---|
| `requirements-clarity` | business analyst | Clarity scoring rubric |
| `faion-business-analyst` | analyst, architect, reviewer | BA method checklists and templates |
| `agile-product-owner` | analyst, architect, reviewer, coordinator | INVEST stories, epics, backlog |
| `pricing-strategy` | business analyst | When the client's product involves pricing |
| `frontend-to-backend-requirements` | architect, reviewer | Screen data needs |

## Related

[apeiron-skills](https://github.com/apeiron-M/apeiron-skills) is the Powerhouse-specific version of this pipeline. It specifies and builds Powerhouse document models, reducers, editors and subgraphs, and follows Powerhouse's patterns and delivery lifecycle.
