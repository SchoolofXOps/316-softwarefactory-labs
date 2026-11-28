Issue state after the run: OPEN

Labels: `factory:ready`, `needs-human`, `check:initial-migration-note`

## Comment 1

<!-- factory-admission -->
**Admission: ready.** Risk tier: low. A maintainer still decides whether to build it.

## Comment 2

<!-- factory-implementer -->
**Stopped after 2 repair rounds and handed to a person.** The workflow's own checks still fail, so the agent's work was not offered as a pull request. No pull request was opened and no branch was pushed.

What failed after the last round:

```text
=== FAIL acceptance initial-migration-note 1/1 (exit 1) ===
$ uv run python factory/acceptance.py builtin initial-migration-note
migrations/0001_initial.sql does not define a note column on audit_log. The acceptance check reads that file; a later migration does not count.
```

The job summary on the run page has the evidence block. The attempt's changes and the check output are in the run's `factory-run` artifact for 7 days.

The ticket now has `needs-human` and `factory:build` was taken off. To try again, fix what is described above, then apply `factory:build` to the ticket again. The label was taken off so that applying it starts a fresh run.

Run: https://github.com/<you>/courseflow-factory/actions/runs/46146930619
