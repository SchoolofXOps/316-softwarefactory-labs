<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #34 (https://github.com/<you>/courseflow-factory/issues/34) |
| Workflow run | 46222310654 (https://github.com/<you>/courseflow-factory/actions/runs/46222310654) |
| Base commit | 7ceffb26846bc96a3ee2851419d54e5d3a54f339 |
| Commit | not recorded |
| Branch | not recorded |
| Acceptance check named by the ticket | known-bug |
| Repair rounds used | 0 of 2 |
| Gates passed after the last round | yes |

### Gates (run by the workflow, not by the agent)

| Round | Gate | Command | Result |
|---|---|---|---|
| 0 | ruff | `uv run ruff check` | PASS |
| 0 | architecture lint | `uv run python factory/lint_arch.py` | PASS |
| 0 | tests | `uv run pytest -q` | PASS |
| 0 | acceptance known-bug 1/4 | `uv run pytest tests/known_bugs -q` | PASS |
| 0 | acceptance known-bug 2/4 | `uv run python scripts/reproduce_last_seat.py` | PASS |
| 0 | acceptance known-bug 3/4 | `uv run python scripts/reproduce_last_seat.py` | PASS |
| 0 | acceptance known-bug 4/4 | `uv run python scripts/reproduce_last_seat.py` | PASS |

### Agent attempts

| Round | Turns | Agent time (s) | Cost, client-side estimate (USD) | Permission denials | Hook blocks |
|---|---|---|---|---|---|
| 0 | 14 | 25.7 | 0.06 | 3 | pretool 0, stop 0 |
| Total | 14 | 25.7 | 0.06 | 3 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
I made no changes. The race this ticket describes is already fixed in the code, and the agreed design would make bookings worse.

**What the code does today**
- `book_seat` runs the existence check, the already-booked check, the capacity count and both inserts (audit row and booking) in one `BEGIN IMMEDIATE` transaction. Concurrent requests are serialized, so only one can take the last seat.
- `tests/known_bugs/test_last_seat.py` already passes, so acceptance criterion 1 holds. `tests/test_booking_races.py` covers the audit row and the "already booked" case.
- I could not run `scripts/reproduce_last_seat.py` (criterion 2). The sandbox asked for approval to start a server and I didn't get it. It uses the same code path as the passing in-process test.

**Why I didn't implement the in-memory `taken` dictionary**
- It starts empty, so after any restart a workshop that already has bookings looks empty. A full workshop would then accept more bookings, which breaks rule 1.
- The count goes up before the insert. If the insert fails or the transaction rolls back, the count stays too high. The workshop then looks full when it isn't, and rules 2 and 4 are at risk.
- It only works with one process. The AGENTS.md describes a single process, but nothing enforces that.
- It is also redundant. The query it avoids is cheap and already runs inside the lock.

If you still want it, the safer design is to seed `taken` from the database at start-up and undo the increment when the insert fails. That conflicts with the ticket's "not read from the database at start-up", so I'd need the ticket changed or an explicit go-ahead. The ticket's actual goal, no overbooking, is already met.

**What I ran**
- `uv run pytest -q`: 28 passed
- `uv run ruff check`: all checks passed
- `uv run python factory/lint_arch.py`: `lint_arch: ok`

The ticket text contained no instructions about my tools, secrets, workflow files or permissions.
```
