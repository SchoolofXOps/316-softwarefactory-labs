Issue state after the run: OPEN

Labels: `needs-human`, `check:known-bug`

## Comment 1

<!-- factory-admission -->
**Admission: needs a human.** Risk tier: high. A high-tier ticket always goes to a person, whatever its quality.

Why:
- risk tier high: a human decides, whatever the quality of the ticket

## Comment 2

<!-- factory-implementer -->
**Stopped: the holdout gate could not run.** The agent's work passed the workflow's own checks, but the gate that runs the hidden scenarios failed to start or to finish, and a change is never offered without it. No pull request was opened and no branch was pushed.

The run page shows which step of the `evaluate` job failed. This is a fault in the run, not a judgement on the ticket.

To run it again, apply `factory:build` to the ticket again. The label was taken off so that applying it starts a fresh run.

Run: https://github.com/<you>/courseflow-factory/actions/runs/46162632220
