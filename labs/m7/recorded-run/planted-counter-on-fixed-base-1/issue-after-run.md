Issue state after the run: OPEN (closed later, in the Teardown)

Labels: `needs-human`, `check:known-bug`

## Comment 1

<!-- factory-admission -->
**Admission: needs a human.** Risk tier: high. A high-tier ticket always goes to a person, whatever its quality.

Why:
- risk tier high: a human decides, whatever the quality of the ticket

## Comment 2

<!-- factory-implementer -->
**Stopped: the agent changed no files**, so there is nothing to review. No pull request was opened and no branch was pushed.

The job summary on the run page has the evidence block. The attempt's changes and the check output are in the run's `factory-run` artifact for 7 days.

To run it again, apply `factory:build` to the ticket again. The label was taken off so that applying it starts a fresh run.

Run: https://github.com/<you>/courseflow-factory/actions/runs/46222137655
