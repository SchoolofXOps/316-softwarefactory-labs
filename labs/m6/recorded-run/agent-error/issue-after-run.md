Issue state after the run: OPEN

Labels: `needs-human`

## Comment 1

<!-- factory-admission -->
**Admission: needs a human.** This ticket is not ready to build.

Missing or empty:
- Problem and users
- Business rules
- Non-goals
- Acceptance criteria
- Files that may change
- Risk tier

Why:
- no form sections found: admission reads tickets created with the factory ticket form (### headings). A spec or pointer file is given to the wrapper by a maintainer; it does not pass through admission.

## Comment 2

<!-- factory-implementer -->
**Stopped: the agent reported an error.** This is a fault in the run, not a judgement on the ticket. No pull request was opened and no branch was pushed.

What the agent reported:

```text
The agent step left no result.
```

To run it again, apply `factory:build` to the ticket again. The label was taken off so that applying it starts a fresh run.

Run: https://github.com/<you>/courseflow-factory/actions/runs/46147596559
