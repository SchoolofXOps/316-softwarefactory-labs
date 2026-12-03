<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #89 (https://github.com/OWNER/REPO/issues/89) |
| Workflow run | 46905582386 (https://github.com/OWNER/REPO/actions/runs/46905582386) |
| Base commit | f79727d6adf9dfae2a93c40ad18e780ad1851f14 |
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

| Round | Turns | Agent time (s) | Cost, client-side estimate (USD) | Permission denials | Hook blocks |
|---|---|---|---|---|---|
| 0 | 7 | 20.8 | 0.04 | 0 | pretool 0, stop 0 |
| Total | 7 | 20.8 | 0.04 | 0 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.
