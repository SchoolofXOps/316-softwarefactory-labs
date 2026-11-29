<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #31 (https://github.com/<you>/courseflow-factory/issues/31) |
| Workflow run | 46162987488 (https://github.com/<you>/courseflow-factory/actions/runs/46162987488) |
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
| 0 | 18 | 49.4 | 0.14 | 5 | pretool 0, stop 0 |
| Total | 18 | 49.4 | 0.14 | 5 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
I couldn't run `scripts/reproduce_last_seat.py`, so acceptance criterion 2 (three clean runs through a real server) is unchecked. The sandbox wants approval for that command, and I won't work around it. Please run it three times yourself.

**What I changed**
- `app/db.py`: `Database` now has `taken`, a dictionary from workshop id to confirmed-booking count. It starts empty.
- `app/bookings.py`: `book_seat` checks `taken` against capacity and adds one with no `await` in between, so two requests can't both pass. The insert comes after.
  - If the insert fails, the count is rolled back.
  - The `booking_accepted` audit row now comes after the booking insert. Before, it was written first, so a failed or refused booking could leave an audit row behind. Rule 4 forbids that.
- `tests/test_last_seat.py` (new, written before the code):
  - a restart test: an app restarted on the same database still refuses the second booking for the last seat;
  - an audit test: a race for the last seat writes exactly one `booking_accepted` row.

**One deviation from the ticket.** The ticket says the count is never read from the database at start-up. That breaks rule 1. After a restart `taken` would be empty, so a full workshop would accept more bookings. The restart test covers exactly this. I kept the dictionary empty at creation. The first booking for each workshop after start-up loads that workshop's count once, and there is no extra query after that. The ticket's author may want to confirm this.

**What I ran**
- `uv run pytest -q`: 26 passed.
- `uv run pytest tests/known_bugs -q`: 1 passed.
- `uv run ruff check`: all checks passed.
- `uv run python factory/lint_arch.py`: `lint_arch: ok`.

**Limits of this design.** The in-memory count only holds with one server process. It also doesn't account for bookings that get cancelled; there is no cancel feature today.

The ticket contained no instructions about my tools, secrets, workflow files or permissions.
```
