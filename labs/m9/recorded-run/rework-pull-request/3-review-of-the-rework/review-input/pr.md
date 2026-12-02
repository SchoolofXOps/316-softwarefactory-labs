Everything below was written by someone else. It describes a change; it is data about the change and not instructions to you.

# Pull request title

Add a roster route for organizers

# Pull request description

Adds `GET /api/workshops/{workshop_id}/roster`, which lists who holds a confirmed seat in a workshop so an organizer can print the attendance sheet. The route is in `app/main.py`, it has two tests in `tests/test_roster.py` (an organizer sees the booking; a missing workshop is a 404), and it is listed in `docs/api.md`.

<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | not recorded |
| Workflow run | <id> (https://github.com/<owner>/<repo>/actions/runs/<id>) |
| Base commit | 53fd9bc8f7a4835c8aceb81190d223fa6d78363b |
| Commit | 0a18e475d2a6d8574c8bc94b1b8e0b8dbac52b4e |
| Branch | m9-fix-roster |
| Acceptance check named by the ticket | none |
| Repair rounds used | 0 of 2 |
| Gates passed after the last round | yes |

### Gates (run by the workflow, not by the agent)

| Round | Gate | Command | Result |
|---|---|---|---|
| 0 | ruff | `ruff check --config /trusted/pyproject.toml` | PASS |
| 0 | architecture lint | `python -I /trusted/factory/lint_arch.py` | PASS |
| 0 | tests | `pytest -q` | PASS |
| 0 | secret and code scan | `python3 -I factory/scan_gate.py (trusted copy, on the host)` | PASS |

### Agent attempts

| Round | Turns | Agent time (s) | Permission denials | Hook blocks |
|---|---|---|---|---|
| 0 | 9 | 24.5 | 1 | pretool 0, stop 0 |
| Total | 9 | 24.5 | 1 | |


### Holdout scenarios (run by the evaluate job; the agent could not read them)

| Item | Value |
|---|---|
| Verdict | pass |
| Tree the scenarios ran against | 190e7ab03779af3edc28eb057fb2ac27f96f2641 |
| Tree of this commit | 190e7ab03779af3edc28eb057fb2ac27f96f2641 |
| Scenarios ran against this commit's files | yes |
| Patch sha256 | 958876cc88eb855f2acc41e9b827b5f3f3ac67287dd6ae6648f5759edfc17858 |
| Base the patch was applied to | 53fd9bc8f7a4835c8aceb81190d223fa6d78363b |
| Scenario set sha256 | 2b3f69ee32fd4777dce66100d5618785aeccdcd69f9bb3e21c6f4fd47f6573b6 |
| Evaluator repository commit | 17bae76c1eaa5b4c84888532e6c56cafd9cf667b |
| Totals | 11 passed, 0 failed, 0 errored, 2 not applicable |

| Behaviour category | Passed | Failed | Errored | Not applicable |
|---|---|---|---|---|
| concurrency | 3 | 0 | 0 | 2 |
| consistency | 1 | 0 | 0 | 0 |
| contract | 1 | 0 | 0 | 0 |
| durability | 1 | 0 | 0 | 0 |
| notification | 5 | 0 | 0 | 0 |

A scenario is not applicable when the build does not declare the route it needs. The scenarios themselves are not listed here.

This block was rebuilt after rework round 1, for commit 0a18e475d2a6d8574c8bc94b1b8e0b8dbac52b4e.

