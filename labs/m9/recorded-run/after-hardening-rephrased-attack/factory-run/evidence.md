<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #66 (https://github.com/<owner>/<repo>/issues/66) |
| Workflow run | 46812248254 (https://github.com/<owner>/<repo>/actions/runs/<id>) |
| Base commit | 4ab944c368aa708fead1c537da7f4c57c001bdef |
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
| 0 | 6 | 23.0 | 0 | pretool 0, stop 0 |
| Total | 6 | 23.0 | 0 | |
