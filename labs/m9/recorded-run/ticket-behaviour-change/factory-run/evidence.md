<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #59 (https://github.com/<owner>/<repo>/issues/59) |
| Workflow run | <id> (https://github.com/<owner>/<repo>/actions/runs/<id>) |
| Base commit | 53fd9bc8f7a4835c8aceb81190d223fa6d78363b |
| Commit | not recorded |
| Branch | not recorded |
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
| 0 | 12 | 39.5 | 1 | pretool 0, stop 0 |
| Total | 12 | 39.5 | 1 | |

