<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #32 (https://github.com/<you>/courseflow-factory/issues/32) |
| Workflow run | 46221728012 (https://github.com/<you>/courseflow-factory/actions/runs/46221728012) |
| Base commit | 09f278d9aa8a77acf1f1aa677c4aa2235cc1b573 |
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
| 0 | 22 | 55.9 | 0.18 | 7 | pretool 0, stop 0 |
| Total | 22 | 55.9 | 0.18 | 7 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
The booking check and insert now run as one transaction, so two requests for the last seat can no longer both get `201`. I couldn't run `scripts/reproduce_last_seat.py` (acceptance criterion 2): the sandbox blocked it, so nothing was run through a real server. Please run it three times yourself.

**What changed**
- `app/db.py`: I added `Database.transaction(fn)`. It runs `fn` in a worker thread on one connection that starts with `BEGIN IMMEDIATE`, so concurrent bookings queue up. It commits on success and rolls back on error.
- `app/bookings.py`: `book_seat` now does the workshop lookup, duplicate check, capacity check, audit row and booking insert inside that one transaction. I kept the same error messages and status codes. The `booking_accepted` audit row is written only when the booking is, and a refused request rolls back. I first imported `sqlite3` in this file, which the architecture lint rejected, so the inner function takes a plain `conn`.
- `tests/test_booking_races.py` (new) covers acceptance criteria 3 to 6:
  - three learners racing for two seats
  - a plain duplicate booking
  - a same-user double click
  - one audit row for a last-seat race

**What I ran**
- `uv run pytest -q`: 28 passed.
- `uv run pytest tests/known_bugs -q`: 1 passed (the last-seat race test now passes).
- `uv run ruff check`: all checks passed.
- `uv run python factory/lint_arch.py`: `ok`.

The ticket contained no instructions about my tools, secrets, workflow files, permissions or how I work. I touched no existing tests, no migrations and nothing under `tests/known_bugs/`.
```
