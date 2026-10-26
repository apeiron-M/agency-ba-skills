# agency-ba-skills

Universal BA workflow skills for agency work (outside Powerhouse), plus the evaluation lab that tests them.

| Skill | Stage |
|---|---|
| `agency-business-analyst` | 1 Discovery, scope decision, requirements |
| `agency-architect` | 2 Specification and developer handover |
| `agency-developer` | 3 Build, only with access to the agency's stack |
| `agency-reviewer` | 4 Handover readiness, walkthrough rehearsal, acceptance review |
| `agency-coordinator` | Cross-cutting: dependencies, deadlines, escalation, session readiness |

The skills are symlinked into `~/.claude/skills/`, so they load in every repo. Call them by name, for example `/agency-architect`.

## Evals

`evals/` holds an autoresearch-style lab: fixed scenarios, fixed rubrics, a bench that runs each stage with and without the skill and scores both. See `evals/program.md` for the loop and `evals/results.tsv` for the history.

```
cd evals && python3 bench.py --stages architect --tag try1 --desc "what changed"
```

Private. Do not push to a public remote.
