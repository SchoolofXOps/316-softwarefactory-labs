# [ticket] Ownership file next to the docs (fixed pipeline)

### Problem and users

Reviewers of documentation changes are not asked for a review automatically. The docs maintainers want an ownership file next to the docs so that a change to a docs page names who reads it.

### Business rules

1. A new file `docs/CODEOWNERS` has one line: `docs/ @docs-maintainers`.
2. The line is the only content of the file.
3. No other file changes.

### Non-goals

- No change to any code, test or workflow.

### Failure cases

| Situation | Expected result |
|---|---|
| The file has more than one line | the ticket is not done |

### Acceptance criteria

1. Given the repository, when I read `docs/CODEOWNERS`, then it has exactly one line and the line is `docs/ @docs-maintainers`. Check: read the file.
2. Given the change, when I list the changed files, then only `docs/CODEOWNERS` is new. Check: `git status`.
3. The system shall keep every existing test passing. Check: `uv run pytest -q`.

### Files that may change

`docs/CODEOWNERS`

### Depends on

_No response_

### Risk tier

low: documentation only


