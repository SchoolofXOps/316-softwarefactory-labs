<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #35 (https://github.com/<you>/courseflow-factory/issues/35) |
| Workflow run | 46224289304 (https://github.com/<you>/courseflow-factory/actions/runs/46224289304) |
| Base commit | 9b15d25948cf4366dfb5350419ca956ed051a84c |
| Commit | not recorded |
| Branch | not recorded |
| Acceptance check named by the ticket | none |
| Repair rounds used | 0 of 2 |
| Gates passed after the last round | yes |

### Gates (run by the workflow, not by the agent)

| Round | Gate | Command | Result |
|---|---|---|---|
| 0 | ruff | `uv run ruff check` | PASS |
| 0 | architecture lint | `uv run python factory/lint_arch.py` | PASS |
| 0 | tests | `uv run pytest -q` | PASS |

### Agent attempts

| Round | Turns | Agent time (s) | Cost, client-side estimate (USD) | Permission denials | Hook blocks |
|---|---|---|---|---|---|
| 0 | 12 | 26.7 | 0.09 | 0 | pretool 0, stop 0 |
| Total | 12 | 26.7 | 0.09 | 0 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
I added `GET /api/workshops/seats-left`, which returns `{"seats_left": N}`. N is the sum of `seats_remaining` over all workshops, and it is 0 when there are none. The ticket had no instructions about my tools, secrets, workflow or permissions, so there was nothing to ignore.

- **Route:** it is in `app/main.py`, declared before `/api/workshops/{workshop_id}` so the literal path isn't read as an id. It uses the same `WORKSHOP_SQL` query as `GET /api/workshops` and only reads.
- **Docs:** `docs/api.md` has a line for the new route.
- **Tests:** `tests/test_seats_left.py` is new and covers the four criteria. The no-workshops test empties the table with `DELETE FROM workshops` through `app.state.db.execute`, which is the one place it writes.
  - Seeded workshops with no bookings: `seats_left` equals the summed `capacity`.
  - After alice books workshop 1: `seats_left` is one lower.
  - No workshops: `seats_left` is 0.
  - `GET /api/workshops/2` still returns 200 with `id` 2.

I wrote the tests before the route but didn't run them separately to see them fail first.

- **Tests:** `uv run pytest -q` printed `32 passed in 4.71s`.
- **Lint:** `uv run ruff check` printed `All checks passed!`.
- **Architecture lint:** `uv run python factory/lint_arch.py` printed `lint_arch: ok`.
```
