# program.md: autoresearch for the agency BA skills

Adapted from karpathy/autoresearch (`program.md`) and obra/superpowers (`writing-skills`). The human edits this file; the agent edits only the skills.

## What is fixed (do not edit during a run)

- `scenarios/`: the client briefs, requirements, seeded-defect handover, dependency register.
- `tasks/`: the task text, identical for the skill and the control variant.
- `rubrics/`: binary checks. A check is changed only by the human, between runs, and then the baseline is re-run.
- `bench.py`: runner, judge and scoring.

## What may change

`skills/agency-*/` only: `SKILL.md` and its `references/`.

## Metric

Score = share of rubric checks passed (plus the deterministic "no em dash" check), averaged over runs. Higher is better. The control score (same task, no skill) shows what the skill adds: **a check the control already passes is not evidence for the guidance behind it** (superpowers: "if the control doesn't show the failure, don't write the guidance").

## Loop

1. The first run is always the unmodified baseline: `python3 bench.py --tag baseline --status baseline`.
2. Pick the failing check with the biggest gap. Write one hypothesis: which skill text causes it.
3. Make **one** change to fix it, matched to the failure (superpowers): rule ignored under pressure → explicit prohibition; right rule but wrong output shape → a positive recipe or template field; missing element → required field in the template.
4. Commit: `git commit -am "exp: <change>"`.
5. Re-run only the affected stage: `python3 bench.py --stages <stage> --variants skill --tag <exp> --desc "<change>"`.
6. Keep the commit if the stage score improves and no check that passed every time now fails, **or** if the score holds (within one check) while output length or run time drops by 20 percent or more: efficiency is an explicit goal of this pipeline. Read the judge's evidence before calling a dip a regression; a dip whose quoted evidence satisfies the check is judge noise. Otherwise revert the commit. Record the status in `results.tsv` either way.
7. **Simplicity criterion**: equal score with less text is a win. Removing guidance that the control already satisfies is a good experiment.
8. A run that crashes, times out (10 minutes) or produces under 200 characters scores 0 and is logged as a crash.

## Budget

Each experiment costs real model runs. Stop at the agreed budget, or when three experiments in a row are discarded, and report.

## Notes for the next revision

- **Print mode has no Skill tool or Write tool here.** Stage skills load through their slash command, but cannot call other skills, so every stage must be self-contained and read helpers by file path. `simulate.py` writes files through shell commands in accept-edits mode.
- **Rubric conflict to resolve:** A16 ("no dated project plan") fails on success-measure targets with a time window, which A12 requires. Exempt success-measure targets in the next rubric version and re-run the baseline.
- **Judge noise:** single judge calls flipped checks on identical outputs; keep `--votes 3` or more.
