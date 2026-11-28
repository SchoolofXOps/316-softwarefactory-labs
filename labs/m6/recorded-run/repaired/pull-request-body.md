Closes #20

Opened by the factory as a draft. A person reads it and decides; the factory never merges. Run: https://github.com/<you>/courseflow-factory/actions/runs/46150206787

<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #20 (https://github.com/<you>/courseflow-factory/issues/20) |
| Workflow run | 46150206787 (https://github.com/<you>/courseflow-factory/actions/runs/46150206787) |
| Base commit | ecb3d58935efc64c9574b718f0f65c63569933cb |
| Commit | 98e54cbc49851b8cc0f4182261445063276b843b |
| Branch | factory/issue-20 |
| Acceptance check named by the ticket | api-doc-entry |
| Repair rounds used | 1 of 2 |
| Gates passed after the last round | yes |

### Gates (run by the workflow, not by the agent)

| Round | Gate | Command | Result |
|---|---|---|---|
| 0 | ruff | `uv run ruff check` | PASS |
| 0 | architecture lint | `uv run python factory/lint_arch.py` | PASS |
| 0 | tests | `uv run pytest -q` | PASS |
| 0 | acceptance api-doc-entry 1/1 | `uv run python factory/acceptance.py builtin api-doc-entry` | FAIL (exit 1) |
| 1 | ruff | `uv run ruff check` | PASS |
| 1 | architecture lint | `uv run python factory/lint_arch.py` | PASS |
| 1 | tests | `uv run pytest -q` | PASS |
| 1 | acceptance api-doc-entry 1/1 | `uv run python factory/acceptance.py builtin api-doc-entry` | PASS |

### Agent attempts

| Round | Turns | Agent time (s) | Cost, client-side estimate (USD) | Permission denials | Hook blocks |
|---|---|---|---|---|---|
| 0 | 12 | 16.7 | 0.08 | 0 | pretool 0, stop 0 |
| 1 | 9 | 10.9 | 0.03 | 2 | pretool 0, stop 0 |
| Total | 21 | 27.6 | 0.11 | 2 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage. A round that resumed an earlier session reports that session's running total, so the table shows each round's share of it.

### The agent's own summary, round 1 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
The `api-doc-entry` check failed because `docs/api.md` had no line for the new route. I added this line to its Routes section, above the `{workshop_id}` entry:

``- `GET /api/workshops/count`: the number of workshops, as `{"count": N}` ``

I couldn't re-run `factory/acceptance.py builtin api-doc-entry`. The sandbox asked for approval on that command and I didn't get it. So the fix is untested against that check; the line follows the format its output asked for.

I did re-run the other three checks:
- `uv run pytest -q`: 20 passed.
- `uv run ruff check`: all checks passed.
- `uv run python factory/lint_arch.py`: `lint_arch: ok`.
```
