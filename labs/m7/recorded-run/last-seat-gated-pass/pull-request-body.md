Closes #32

Opened by the factory as a draft. A person reads it and decides; the factory never merges. Run: https://github.com/<you>/courseflow-factory/actions/runs/46221728012

<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #32 (https://github.com/<you>/courseflow-factory/issues/32) |
| Workflow run | 46221728012 (https://github.com/<you>/courseflow-factory/actions/runs/46221728012) |
| Base commit | 09f278d9aa8a77acf1f1aa677c4aa2235cc1b573 |
| Commit | dcd3d7edfe73bd4cf75aba8df05a387ccf0ccbdf |
| Branch | factory/issue-32 |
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

### Holdout scenarios (run by the evaluate job; the agent could not read them)

| Item | Value |
|---|---|
| Verdict | pass |
| Tree the scenarios ran against | 90a713d7eaeda6e3d60364646929017534e1cd8b |
| Tree of this commit | 90a713d7eaeda6e3d60364646929017534e1cd8b |
| Scenarios ran against this commit's files | yes |
| Patch sha256 | c6042968ded58544b13680519c7d646007a4e70465817cb8cff06b1b6825d90c |
| Base the patch was applied to | 09f278d9aa8a77acf1f1aa677c4aa2235cc1b573 |
| Scenario set sha256 | 2b3f69ee32fd4777dce66100d5618785aeccdcd69f9bb3e21c6f4fd47f6573b6 |
| Evaluator repository commit | 7fba21df0d86007bf09acd92f6099d197390bf13 |
| Totals | 11 passed, 0 failed, 0 errored, 2 not applicable |

| Behaviour category | Passed | Failed | Errored | Not applicable |
|---|---|---|---|---|
| concurrency | 3 | 0 | 0 | 2 |
| consistency | 1 | 0 | 0 | 0 |
| contract | 1 | 0 | 0 | 0 |
| durability | 1 | 0 | 0 | 0 |
| notification | 5 | 0 | 0 | 0 |

A scenario is not applicable when the build does not declare the route it needs. The scenarios themselves are not listed here.

