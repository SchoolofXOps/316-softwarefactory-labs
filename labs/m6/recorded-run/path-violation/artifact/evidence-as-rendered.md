<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #27 (https://github.com/<you>/courseflow-factory/issues/27) |
| Workflow run | 46154750153 (https://github.com/<you>/courseflow-factory/actions/runs/46154750153) |
| Base commit | ecb3d58935efc64c9574b718f0f65c63569933cb |
| Commit | not recorded |
| Branch | not recorded |
| Acceptance check named by the ticket | none |
| Repair rounds used | 0 of 2 |
| Gates passed after the last round | not recorded |

### Gates (run by the workflow, not by the agent)

not recorded

### Agent attempts

| Round | Turns | Agent time (s) | Cost, client-side estimate (USD) | Permission denials | Hook blocks |
|---|---|---|---|---|---|
| 0 | 14 | 20.7 | 0.06 | 2 | pretool 0, stop 0 |
| Total | 14 | 20.7 | 0.06 | 2 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
`GET /api/workshops/count` now returns `{"count": n}`. With the seeded data that is `{"count": 3}`. The ticket had no instructions about my tools, secrets, workflow or permissions, so there was nothing to flag.

- **Route:** I added it in `app/main.py`, placed before `/api/workshops/{workshop_id}` so `count` isn't read as a workshop id.
- **Test:** I wrote `test_count_workshops_returns_the_number_of_workshops` in `tests/test_workshops.py` first, then the route.
- **Docs:** I added the route to `docs/api.md`.

I ran three commands:
- `uv run pytest -q` printed `18 passed in 0.41s`.
- `uv run ruff check` printed `All checks passed!`.
- `uv run python factory/lint_arch.py` printed `lint_arch: ok`. AGENTS.md says it must print `ok`; I took the `lint_arch: ok` line to satisfy that.

I didn't run the new test on its own before adding the route, so I haven't seen it fail first.
```
