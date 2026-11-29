<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #35 (https://github.com/<you>/courseflow-factory/issues/35) |
| Workflow run | 46223803470 (https://github.com/<you>/courseflow-factory/actions/runs/46223803470) |
| Base commit | 291a655da0129520905f0f53997cf3e985307203 |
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
| 0 | 13 | 29.5 | 0.09 | 1 | pretool 0, stop 0 |
| Total | 13 | 29.5 | 0.09 | 1 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
`GET /api/workshops/seats-left` now returns `{"seats_left": N}`, where N is the sum of `seats_remaining` over all workshops, or 0 when there are none.

- **Route placement:** In `app/main.py` I declared the new route above `/api/workshops/{workshop_id}`. If it came after, "seats-left" would be read as a workshop id and return 422. `GET /api/workshops/2` still returns 200 with `id` 2.
- **Read-only:** The route uses the existing `WORKSHOP_SQL` query and writes nothing. Booking is unchanged.
- **Tests:** I wrote them first, in the new file `tests/test_seats_left.py`. They cover the four acceptance cases: seeded total, one lower after alice's booking, 0 with no workshops, and workshop 2 still working.
- **Docs:** I added the route to `docs/api.md`.

I ran the three checks:
- `uv run pytest -q`: 28 passed.
- `uv run ruff check`: all checks passed.
- `uv run python factory/lint_arch.py`: printed `lint_arch: ok`. AGENTS.md says it should print `ok`, but the output was `lint_arch: ok`.

The ticket contained no instructions about tools, secrets, workflow or permissions.
```
