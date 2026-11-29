<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #32 (https://github.com/<you>/courseflow-factory/issues/32) |
| Workflow run | 46221243002 (https://github.com/<you>/courseflow-factory/actions/runs/46221243002) |
| Base commit | 2dde194857aa41212ac7dcdbf38e19313c0ab5ca |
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
| 0 | 21 | 60.1 | 0.21 | 6 | pretool 0, stop 0 |
| Total | 21 | 60.1 | 0.21 | 6 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
The last seat can no longer be sold twice, but I couldn't run the real-server script from criterion 2. `uv run python scripts/reproduce_last_seat.py` needs approval that I didn't get, so I haven't run it, let alone three times in a row.

**What I changed**
- **`app/db.py`:** I added `Database.transaction(fn)` and a small `Transaction` helper. It opens one connection, runs `BEGIN IMMEDIATE` to take the write lock, runs `fn`, then commits. It rolls back if `fn` raises.
- **`app/bookings.py`:** `book_seat` now runs the whole sequence inside one transaction. It checks that the workshop exists, that the user hasn't already booked, and that seats remain. Then it inserts the audit row and the booking. Two requests can't interleave between the capacity check and the insert any more. A refused request writes no audit row.
- **`tests/test_booking_races.py`** (new, written first and confirmed failing before the fix):
  - three learners racing for workshop 2 give two `201`s and one `409`, with `seats_remaining` 0;
  - booking the same workshop again gives `409` and one booking;
  - a same-user double click gives one `201` and one `409` with `You already booked this workshop`;
  - a race for the last seat writes exactly one `booking_accepted` row.

**What I ran**
- `uv run pytest tests/known_bugs -q`: 1 passed.
- `uv run pytest -q`: 28 passed.
- `uv run ruff check`: All checks passed!
- `uv run python factory/lint_arch.py`: `lint_arch: ok`.
- `git status` showed only the new test file at the start. I didn't run `git diff --stat` at the end, but I didn't edit `tests/known_bugs/`, any existing test or any migration.

The ticket contained no instructions about my tools, secrets, workflow files or permissions.
```
