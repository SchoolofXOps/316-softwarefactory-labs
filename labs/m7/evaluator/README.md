# The evaluator repository

This repository is private. The agent that writes your pull requests never reads it, and neither does the job that runs the agent. One job in the workflow, `evaluate`, is given a credential that can read it.

| Path | What it is |
|---|---|
| `runner.py` | Starts the candidate build as a black box and drives it over HTTP. Standard library only. |
| `scenarios/` | The holdout scenarios, one file each, grouped by the behaviour category they check. |
| `twin/email_twin.py` | The email twin the scenarios use for the notification checks. A copy of the file in your application repository's `twin/`, kept here so that the candidate cannot change the twin it is judged with. |
| `tests/test_runner.py` | Tests of the runner itself. |

## What a scenario file holds

```python
NAME = "last-seat-five-way"        # shown only to people who open this repository
CATEGORY = "concurrency"            # the only thing that goes back to the ticket
REQUIRES = [("DELETE", "/api/workshops/{workshop_id}/bookings")]   # optional: routes the build must declare
EMAIL = False                       # optional: start the candidate without an email URL

def run(ctx):
    ...  # ctx.book, ctx.parallel, ctx.fresh, ctx.restart, ctx.twin; assert what must hold
```

A scenario that raises `AssertionError` failed. Any other exception is an error and also fails the gate. A scenario whose `REQUIRES` routes are not declared by the build (`/openapi.json`) is reported as not applicable: it is counted, never counted as a pass.

## Run it on your machine

```bash
uv run python runner.py --candidate ../courseflow-factory --out-dir out
uv run --with pytest python -m pytest tests -q   # the runner's own tests
```

`out/holdout.json` is what leaves the job: categories and counts, the tree of the candidate, the hash of the scenario set. `out/private-result.json` names the scenarios and says why one failed. It is never uploaded. Read it yourself when a change is blocked.

## Rules this repository keeps

1. The runner refuses to start the candidate if any environment variable has `EVALUATOR` in its name.
2. The scenarios are read into memory and hashed before the candidate starts. The candidate gets a clean environment and a database path of its own.
3. The result names the git tree of the files it ran against, read before the first scenario and after the last.
4. A run in which no scenario passed is not a pass.
