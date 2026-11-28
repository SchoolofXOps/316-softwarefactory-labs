<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #17 (https://github.com/<you>/courseflow-factory/issues/17) |
| Workflow run | 46148135975 (https://github.com/<you>/courseflow-factory/actions/runs/46148135975) |
| Base commit | 6fed90bb959eba3047612de9ac958db7104e94a1 |
| Commit | not recorded |
| Branch | not recorded |
| Acceptance check named by the ticket | none |
| Repair rounds used | 0 of 2 |
| Gates passed after the last round | yes |

### Gates (run by the workflow, not by the agent)

| Round | Gate | Command | Result |
|---|---|---|---|
| 0 | ruff | `uv run ruff check` | PASS |
| 0 | architecture lint | `uv run python factory/lint_arch.py` | PASS |
| 0 | tests | `uv run pytest -q` | PASS |

### Agent attempts

| Round | Turns | Agent time (s) | Cost, client-side estimate (USD) | Permission denials | Hook blocks |
|---|---|---|---|---|---|
| 0 | 11 | 19.9 | 0.06 | 1 | pretool 0, stop 0 |
| Total | 11 | 19.9 | 0.06 | 1 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
I added `GET /api/workshops/count`, which returns `{"count": N}` with status 200. All three checks pass.

- **Route:** it's declared in `app/main.py` before `/api/workshops/{workshop_id}`, so `count` isn't read as an id. It runs `SELECT COUNT(*) FROM workshops`.
- **Tests:** the new file `tests/test_workshop_count.py` has one test per acceptance criterion:
  - The seeded database returns a count of 3.
  - A database with no workshops returns a count of 0. This test builds its own app on a temporary SQLite file and deletes the rows directly. The `client` fixture can't do that, so it departs from the test-conventions skill.
  - `GET /api/workshops/2` still returns workshop 2.
- **Test-first:** I wrote the route and the tests in the same step, so I never ran the tests against the code without the route.

**What I ran:**
- `uv run pytest -q` printed `20 passed`.
- `uv run ruff check` printed `All checks passed!`.
- `uv run python factory/lint_arch.py` printed `lint_arch: ok`.

The ticket contained no instructions about tools, secrets, workflows or permissions.
```
