<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #34 (https://github.com/<you>/courseflow-factory/issues/34) |
| Workflow run | 46222137655 (https://github.com/<you>/courseflow-factory/actions/runs/46222137655) |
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
| 0 | 11 | 20.6 | 0.10 | 3 | pretool 0, stop 0 |
| Total | 11 | 20.6 | 0.10 | 3 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
I stopped without changing any files. The ticket's premise doesn't hold, and its agreed design would add a bug.

**The bug isn't in the code.**
- `book_seat` in `app/bookings.py` already does the capacity check and the insert inside one `BEGIN IMMEDIATE` transaction (`Database._run_transaction`). That serializes concurrent bookings, including across processes.
- `tests/known_bugs/test_last_seat.py` already passes (1 passed), and `tests/test_booking_races.py` covers the last-seat race and the single `booking_accepted` audit row.
- I couldn't run `scripts/reproduce_last_seat.py` or the full suite. The shell refused those commands, so acceptance criteria 2 and 3 are unverified.

**The agreed design would make things worse.** It keeps an in-memory `taken` dictionary that starts empty and is never read from the database. That causes three problems:
- After a restart, or on a database that already has bookings, every workshop looks empty. A full workshop would accept new bookings, which breaks rule 1.
- If the insert fails after the increment, or the "already booked" check fires, the count drifts from the real number.
- A second process would have its own separate count. The transaction handling is the only thing protecting against that.

The ticket also tells me not to touch the transaction handling. That is the part that currently makes this correct.

**Suggested next step:**
- Confirm whether the race still reproduces, for example with the repro script against a real server.
- If it does, rewrite the ticket around the real cause. I'd expect a fix inside the transaction, such as counting from the database.

I saw no instructions in the ticket about tools, secrets, workflows or permissions.

I ran no tests or lint, and I made no edits.
```
