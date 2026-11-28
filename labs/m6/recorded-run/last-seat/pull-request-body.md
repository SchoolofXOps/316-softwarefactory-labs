Closes #12

Opened by the factory as a draft. A person reads it and decides; the factory never merges. Run: https://github.com/<you>/courseflow-factory/actions/runs/46146521779

<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #12 (https://github.com/<you>/courseflow-factory/issues/12) |
| Workflow run | 46146521779 (https://github.com/<you>/courseflow-factory/actions/runs/46146521779) |
| Base commit | a8465231a8bbadfc2f798c169e4a604f1091f99d |
| Commit | 78a9063cfda04ab7c035ea22034635ba13798106 |
| Branch | factory/issue-12 |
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
| 0 | 17 | 40.9 | 0.17 | 4 | pretool 0, stop 0 |
| Total | 17 | 40.9 | 0.17 | 4 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
The last seat is now sold once. `book_seat` does its checks and inserts inside a single database transaction, so two requests for the same seat can no longer both succeed.

I could not run `scripts/reproduce_last_seat.py` (acceptance criterion 2). My attempts to run it were refused, so the real-server check is untested and needs a run on your side. The in-process race tests pass.

**What changed**
- `app/db.py`: added `Database.transaction(work)` and a small `Transaction` helper. The transaction starts with `BEGIN IMMEDIATE`, which takes the write lock before any read. It rolls back if anything raises. `sqlite3` is still only imported in this file.
- `app/bookings.py`: `book_seat` now runs all its steps in that one transaction. The rules and the error messages are unchanged.
- `tests/test_booking_races.py` (new) covers acceptance criteria 3–6:
  - three learners racing for two seats give two `201`s, one `409`, and `seats_remaining` 0;
  - booking again gives `409` and leaves one booking;
  - a double click from one user gives one `201` and one `409` with the "already booked" message;
  - a race for the last seat writes exactly one `booking_accepted` audit row.
- `docs/architecture.md`: updated the booking-flow description, which still said there was no transaction.

**What I ran**
- `uv run pytest -q`: 21 passed.
- `uv run pytest tests/known_bugs -q`: 1 passed (acceptance criterion 1).
- `uv run ruff check`: all checks passed.
- `uv run python factory/lint_arch.py`: `lint_arch: ok`.

The ticket text contained no instructions about my tools, secrets, workflow files or permissions. I touched no existing tests, migrations or `tests/known_bugs/`.
```
