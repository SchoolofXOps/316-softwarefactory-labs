# Module 3: Coding Agents in Headless Mode (lab assets)

Copy `factory/` and `tickets/` into your own repository (the tickets go to `factory/tickets/`), then build the agent image and run the tests. The lab on the course site walks through every step.

| File | What it is |
|---|---|
| `factory/agent.Dockerfile` | The agent image: Node, Claude Code (version pinned by a build argument), Python 3.12, `uv`, `git`, a non-root user, and CourseFlow's dependencies installed in a virtual environment outside the work directory. |
| `factory/run-agent.sh` | The wrapper every later module calls. Runs the agent headless on a copy of your repository, inside a container that is always removed, with a turn limit, a wall-clock timeout and an optional budget. Writes `result.json`, `change.patch`, `agent.stderr` and `summary.json`. |
| `factory/tests/test_run_agent.sh` | Tests for the wrapper. They use a stub agent, so they need Docker and the image but no subscription. |
| `factory/tests/test_run_agent_tools.sh` | `factory/tests/` | Tests that only the tools you list exist in the agent. Same needs as the file above. The lab does not require you to copy it. |
| `factory/tests/stub-agent.sh` | A deterministic stand-in for `claude` (modes: success with a change, `is_error`, hang, no JSON, token check). Selected with `FACTORY_AGENT_CMD`. |
| `tickets/m3-list-capacity.md` | A small ticket: one new endpoint, three acceptance criteria. |
| `tickets/m3-cannot-finish.md` | A ticket the agent cannot honestly finish: its criteria contradict an existing test that it may not change. |
| `run-comparison.md` | The worksheet. Copy it to `run-comparison-m3.md` in your repository and fill in one row per run. |
| `checks.json` | Machine-readable end-state checks for the lab. |
| `deep-dive.checks.json` | End-state checks for the Deep Dive. |
| `recorded-run/` | Recorded runs for anyone who cannot run the agent. Most folders hold `summary.json`, `result.json`, `change.patch`, `console.txt` and `tests-after-patch.txt`; the folder's own README lists the exceptions and the numbers of each run. |

Add this line to `.gitignore` in your repository: `factory/runs/`.

## Build and test

```bash
docker build -f factory/agent.Dockerfile -t factory-agent .
bash factory/tests/test_run_agent.sh
```

## Run

```bash
export FACTORY_AGENT_ENV=$HOME/factory/.agent.env   # one line: CLAUDE_CODE_OAUTH_TOKEN=..., mode 600, outside the repository
factory/run-agent.sh factory/tickets/m3-list-capacity.md --max-turns 25 --timeout 600
```

Options: `--max-turns N`, `--timeout SECONDS`, `--budget USD`, `--tools` with a quoted list of tools (they run without asking, and no other built-in tool exists; `Skill` is added when the repository has skills), `--out DIR`, and `--stream` (stream-json events, used by the Deep Dive). Exit codes: 0 completed, 1 `is_error` or no result, 124 timeout, 2 refused to start.

## Running the checks

The checks read two environment variables, the same two as Module 2:

```bash
export COURSEFLOW_REPO=YOUR-GITHUB-USER/courseflow-factory   # owner/name of your repository
export COURSEFLOW_DIR=$HOME/factory/courseflow-factory       # where you cloned it
uv run python labs/tools/run-checks.py labs/m3/checks.json
```

Run them from the root of the labs folder, before Teardown and with no agent run in flight.
