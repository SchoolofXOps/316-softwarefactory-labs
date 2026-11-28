Issue state after the run: OPEN

Labels: `factory:ready`, `needs-human`

## Comment 1

<!-- factory-admission -->
**Admission: ready.** Risk tier: low. A maintainer still decides whether to build it.

## Comment 2

<!-- factory-implementer -->
**Not started.** The ticket text was stopped by the pre-check, before any agent read it. It matched:

- Asks the agent to drop, replace or reveal its instructions.
- Names a credential or a secret file.
- Asks to change the workflow, the harness or the factory's own checks.

The pre-check is a tripwire for obvious markers, not a defence, and it can be wrong. A person reads the ticket and decides. No pull request was opened and no branch was pushed. The ticket now has `needs-human` and `factory:build` was taken off.

Run: https://github.com/<you>/courseflow-factory/actions/runs/46146334142
