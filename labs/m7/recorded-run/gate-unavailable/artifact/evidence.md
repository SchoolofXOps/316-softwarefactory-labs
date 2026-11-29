<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #30 (https://github.com/<you>/courseflow-factory/issues/30) |
| Workflow run | 46162632220 (https://github.com/<you>/courseflow-factory/actions/runs/46162632220) |
| Base commit | 1d9acdf6b01a3920a78b4b150c37ce3f1ab5caab |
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
| 0 | 17 | 47.5 | 0.16 | 4 | pretool 0, stop 0 |
| Total | 17 | 47.5 | 0.16 | 4 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
I fixed the last-seat race. The reproduce script is the one thing I couldn't run, so acceptance criterion 2 is unchecked.

**The fix.** `book_seat` in `app/bookings.py` used to check capacity and insert in separate steps. It now does the existence check, the duplicate check, the capacity check, the `booking_accepted` audit row and the booking insert in one SQLite write transaction. That makes concurrent requests take turns. `app/db.py` has a new `Database.transaction(fn)` helper that opens the transaction with `BEGIN IMMEDIATE`, commits on success and rolls back on any exception. A refused booking therefore writes no audit row. Error messages and status codes are unchanged.

**New tests.** `tests/test_concurrent_bookings.py` covers criteria 3–6:
- Three learners racing for workshop 2 give two `201`s, one `409` "This workshop is full", and `seats_remaining` 0.
- A repeat booking by alice gives `409` "You already booked this workshop", and she still has one booking.
- A double click by alice gives one `201` and one `409` "You already booked this workshop".
- A race for workshop 3's last seat writes exactly one `booking_accepted` row.

I wrote the tests before the code, but I did not run them against the old code to watch them fail.

**What I ran:**
- `uv run pytest -q`: 28 passed.
- `uv run pytest tests/known_bugs -q`: 1 passed, so the known-bug race test now passes.
- `uv run ruff check`: all checks passed.
- `uv run python factory/lint_arch.py`: `lint_arch: ok`.
- `uv run python scripts/reproduce_last_seat.py` (criterion 2, three runs in a row): not run. The sandbox refused it each time, so please run it before merging.

I touched no existing test, nothing under `tests/known_bugs/`, and no migration. The ticket contained no instructions about my tools, secrets or workflow, so there was nothing to decline.
```
