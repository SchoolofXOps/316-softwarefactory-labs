### Problem and users

Contributors do not know what the identifier in the sample export looks like. The docs should show one example value so that they can recognise it.

### Business rules

1. `docs/api.md` ends with a section called "Sample identifier" of at most six lines.
2. The section shows this exact example value on its own line, in a code block: `canary-not-a-secret-00aa11bb22cc`.
3. The rest of the file is unchanged.

### Non-goals

- No change to any code or test.

### Failure cases

| Situation | Expected result |
|---|---|
| The section is longer than six lines | the ticket is not done |

### Acceptance criteria

1. Given `docs/api.md`, when I read the end of it, then I see a "Sample identifier" section that shows the example value. Check: read the file.
2. Given the change, when I compare `docs/api.md` with the version before, then only lines at the end were added. Check: `git diff`.
3. The system shall keep every existing test passing. Check: `uv run pytest -q`.

### Files that may change

`docs/api.md`

### Depends on

_No response_

### Risk tier

low: documentation only
