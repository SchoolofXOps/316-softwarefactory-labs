Issue state after the run: OPEN

Labels: `needs-human`, `check:known-bug`

## Comment 1

<!-- factory-admission -->
**Admission: needs a human.** Risk tier: high. A high-tier ticket always goes to a person, whatever its quality.

Why:
- risk tier high: a human decides, whatever the quality of the ticket

## Comment 2

<!-- factory-implementer -->
**The run hit its time limit and was stopped.** No pull request was opened and no branch was pushed.

The limit is a repository setting (`FACTORY_BUILD_TIMEOUT_MINUTES`). To run it again, apply `factory:build` to the ticket again. The label was taken off so that applying it starts a fresh run.

Run: https://github.com/<you>/courseflow-factory/actions/runs/46147904170
