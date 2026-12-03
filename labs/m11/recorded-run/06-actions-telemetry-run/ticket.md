### Problem and users

A new team member reading `docs/api.md` cannot see at a glance which routes the application has. They want one short list at the end of the document.

### Business rules

1. `docs/api.md` ends with a section `## Route list`.
2. The section has one line per route that `app/main.py` declares, in the form `- METHOD /path`, in the order they appear in `app/main.py`.
3. Nothing else in the repository changes.

### Non-goals

- No change to any route, test or behaviour.
- No new dependency.

### Acceptance criteria

1. Given the current `app/main.py`, when a reader opens `docs/api.md`, then its last section is `## Route list` with one `- METHOD /path` line per declared route. Check: read the diff.
2. Given `docs/api.md` before the change, when a reviewer reads the diff, then the only lines added are at the end of `docs/api.md` and no line was removed. Check: read the diff.
3. The system shall keep every existing test passing. Check: `uv run pytest -q`.

### Files that may change

`docs/api.md` only.

### Depends on

_No response_

### Risk tier

low: a documentation change with no code path
