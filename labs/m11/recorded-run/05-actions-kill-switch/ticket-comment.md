<!-- factory-implementer -->
**Not started: the factory is stopped.** The kill switch is on: the repository variable FACTORY_KILL_SWITCH is set.

This is the kill switch or the circuit breaker, not a judgement on the ticket. To start again: set the repository variable `FACTORY_KILL_SWITCH` to `off` (or delete it), or remove `factory/STOP` from the default branch. The breaker closes when a person pushes a fix to the default branch, or after a build succeeds. No pull request was opened and no branch was pushed. Apply `factory:build` again once it is started.

Run: https://github.com/OWNER/REPO/actions/runs/46905243801
