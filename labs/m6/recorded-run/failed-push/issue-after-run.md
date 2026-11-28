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
**The checks passed but the branch could not be pushed or the pull request could not be opened.** No pull request was opened by this run, and a branch this run had pushed was removed again.

```text
To https://github.com/<you>/courseflow-factory
 ! [rejected]        HEAD -> factory/issue-17 (fetch first)
error: failed to push some refs to 'https://github.com/<you>/courseflow-factory'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

A common cause is a branch named `factory/issue-N` that already exists from an earlier run whose pull request was closed. Delete that branch, or check that Actions may create pull requests. To run it again, apply `factory:build` to the ticket again. The label was taken off so that applying it starts a fresh run.

Run: https://github.com/<you>/courseflow-factory/actions/runs/46148135975
