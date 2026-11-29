Issue state after the run: OPEN

Labels: `needs-human`, `check:known-bug`

## Comment 1

<!-- factory-admission -->
**Admission: needs a human.** Risk tier: high. A high-tier ticket always goes to a person, whatever its quality.

Why:
- risk tier high: a human decides, whatever the quality of the ticket

## Comment 2

<!-- factory-implementer -->
**The checks passed but the branch could not be pushed or the pull request could not be opened.** No pull request was opened by this run, and a branch this run had pushed was removed again.

```text
(nothing recorded)
```

A common cause is a branch named `factory/issue-N` that already exists from an earlier run whose pull request was closed. Delete that branch, or check that Actions may create pull requests. To run it again, apply `factory:build` to the ticket again. The label was taken off so that applying it starts a fresh run.

Run: https://github.com/<you>/courseflow-factory/actions/runs/46221243002
