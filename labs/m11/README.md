# Module 11: Observability and cost control, traces, budgets and factory metrics (lab assets)

Copy the pieces into your own repository. Paths below are inside this folder; the right-hand column is where each goes. Module 11 is an overlay on Module 10: only files that are new or changed are here. Everything here was run against a real repository: `recorded-run/` holds what those runs produced, and `recorded-run/RUNS.md` is the one table of them. No kind cluster is needed in this module.

| Here | Goes to | What it is |
|---|---|---|
| `sandbox/sandbox.sh`, `sandbox/images.env` | `sandbox/` | The Module 9 wrapper with two additions. `--telemetry` starts an OpenTelemetry collector on the agent's own internal network and nowhere else; the agent CLI exports traces, metrics and events to it, and the files land in `--out/telemetry/`. The **stop controls** run in the wrapper, outside the model (see below). Both replace the earlier files; `images.env` adds the collector image, pinned by digest. |
| The wrapper's tool list | `sandbox/` | `sandbox.sh agent --tools` names the only built-in tools the agent has (`--tools`), and what runs without asking (`--allowedTools`). `Skill` stays when the work copy has `.claude/skills/`. An empty or invalid list is refused. Tested by `sandbox/tests/test_tools_list.py` (shipped with Module 9). |
| `sandbox/otel/collector.yaml` | `sandbox/otel/` | The sandbox collector: OTLP over HTTP in, an **allow-list** of attributes, one file per signal out. No exporter that sends anything anywhere. |
| `factory/stop_controls.py` | `factory/` | The stop controls: kill switch, usage ceiling, circuit breaker, repeated-error detector, the ledger, and the gate the workflow runs. |
| `factory/telemetry.py` | `factory/` | Reads a run's telemetry files: `trace` (the spans as a tree), `summary` (requests, tool calls, tokens, the reported cost), `scan` (anything outside the allow-list). |
| `factory/run_state.py` | `factory/` | The Module 9 file, extended: the slim execution file keeps tokens, tool calls and the model id field; `record` writes the run record; a round stopped by a control has the outcome `stopped`. Replaces the earlier one. |
| `factory/scorecard.py` | `factory/` | The factory scorecard from the GitHub API (read-only `gh api`) and the run records. |
| `factory/status_text.py`, `factory/protected_paths.py`, `factory/supply_chain_check.py`, `factory/permissions-allowlist.json` | `factory/` | Changed copies: two new ticket messages (`stopped`, `factory_stopped`); `observe/` and `gateway/` are policy paths; `images` also checks the compose files and `sandbox/images.env`; the reviewed hashes of the changed jobs. |
| `github/workflows/implementer.yml` | `.github/workflows/` | The kill switch and the circuit breaker in the `wip` job, before any image is built; telemetry, the ledger and both ceilings on every agent step; the run record and the telemetry leave the build job only through the outbox scan. Replaces the earlier one. |
| `observe/` | `observe/` | The laptop viewer: a collector and Jaeger (the trace viewer), every port on `127.0.0.1` only. |
| `gateway/` | `gateway/` | Optional, for learners with an API key: a LiteLLM gateway with a budget per run, a daily cap and a cost tag per task. Its own `README.md`. Proven here against a local stub, not a real key. |
| `factory/tests/test_*.py`, `factory/tests/fixtures/telemetry-run/`, `sandbox/tests/test_m11_controls.py`, `gateway/tests/` | with the code | Tests for everything above. `sandbox/tests/test_sandbox_boundaries.py` replaces the Module 9 file: its runs now write to the test's own ledger. The fixture is the telemetry of one real run, with the model id replaced by `MODEL_ID`. |
| `deep-dive/m11/` | `deep-dive/m11/` | Measuring honestly: a harness comparison with the model held fixed, counter-metrics, and what the recorded runs show about traces and costs. |
| `recorded-run/` | | One folder per real run and `RUNS.md`. |

## Run the tests

```bash
uv run python -m pytest tests factory/tests deep-dive sandbox/tests gateway/tests -q
uv run ruff check
actionlint .github/workflows/*.yml
uv run python factory/permissions_check.py
uv run python factory/supply_chain_check.py pins
uv run python factory/supply_chain_check.py images
```

The Docker tests skip themselves when Docker or the `factory-agent` image is missing. `sandbox/tests/test_m11_controls.py` uses a stub in place of the agent CLI, so it reaches no model: a stub prints the lines the CLI prints and then hangs, and the controls must stop it from outside.

## What is recorded for every run

Two records, built from what the agent CLI itself reports (its stream-json result and its stream), never from what the agent says:

- **One ledger line per agent call** (`sandbox.sh` appends it; default `~/factory/runs/ledger.jsonl`, on Actions `ledger.jsonl` in the artifact): when, task, commit, exit code, which control stopped it, wall time, turns, tool calls by tool, tokens (input, output, cache read, cache creation, total), the cost as the client reported it, the model id field, and whether the CLI called it an error.
- **One run record per workflow run** (`run-record.json` in the artifact): ticket, task, commit, tree, outcome, and the rounds with their totals. A resumed session reports a running cost total, so each round also has its share.

The model id field is kept in the record, so you can tell runs of different models apart. Nothing in this module prints it. The cost is the client's own estimate from token counts: not a bill and not your plan's usage. A run that a control killed has no result message, so its tokens come from the stream (`tokens_source: stream`) and its cost is `null`.

## Telemetry: what the CLI exports, and what is kept

The vendor's monitoring page lists what the CLI exports with `CLAUDE_CODE_ENABLE_TELEMETRY=1` (https://code.claude.com/docs/en/monitoring-usage): metrics (`claude_code.token.usage`, `claude_code.cost.usage`, `claude_code.session.count` and others), events through the logs protocol (`claude_code.api_request` with `cost_usd`, "Estimated cost in USD", and the token counts; `claude_code.tool_result`; `claude_code.user_prompt`), and, as a beta, traces: "Each user prompt starts a `claude_code.interaction` root span. API calls, tool calls, and hook executions are recorded as its children." Tracing needs `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1` and `OTEL_TRACES_EXPORTER`.

Content is off by default ("Spans redact user prompt text, tool input details, and tool content by default"). The wrapper still sets every content switch to off by name (`OTEL_LOG_USER_PROMPTS=0`, `OTEL_LOG_TOOL_DETAILS=0`, `OTEL_LOG_TOOL_CONTENT=0`, `OTEL_LOG_ASSISTANT_RESPONSES=0`, `OTEL_LOG_RAW_API_BODIES=0`) and turns off the session and account ids on metrics. Identity is a different matter: the same page says `user.email` and `organization.id` are "Always included when available". That is why the collector keeps an **allow-list** instead of deleting known fields: a field nobody chose is dropped, including any a later CLI version adds. The allow-list covers more than attribute names. The collector also blanks every other free-text field (span names, status messages, scope data, metric descriptions and units, log severity text), drops span links and exemplars, and deletes an allowed attribute whose value has the wrong shape (a number where a number belongs, a tool name from the fixed list, a model id of plain characters, a UUID). `telemetry.py scan` is a structural check of the files against the same rules: a field it does not know, or a value of the wrong shape, anywhere in the three files, is a finding. On Actions a round whose telemetry fails it loses its telemetry files before the outbox. The scan runs in the public job log, so it prints a count per location and fixed words, never a name or a value from the files. A few fields keep a short pattern (for example a model id of up to 64 plain characters): they are bounded, not closed.

Where the telemetry goes: on the agent's internal network the collector is the only other listener besides the proxy, it has no route out, and it writes files. On the laptop you read them with `telemetry.py trace` or load them into the viewer (`observe/`). On Actions they go into the artifact through the outbox scan. No telemetry is sent to any outside endpoint, and the proxy logs of the recorded runs hold only tunnels to the model host.

## The stop controls

All of them live in the wrapper (`sandbox.sh`) and in the workflow. The model is never asked to stop itself.

| Control | Where it acts | How it decides | Turn it off or reset |
|---|---|---|---|
| Kill switch | before every agent call; during a call, every 2 seconds (files only); on Actions also in the `wip` job | a file `factory/STOP` on the default branch, the file `~/factory/STOP` on a laptop (`FACTORY_STOP_FILE`), or the repository variable `FACTORY_KILL_SWITCH` set to anything but `off` | delete the file, or set the variable to `off` |
| Usage ceiling, per call | during a call, every 2 seconds | the call's own tokens from its stream, every response counted once, cache reads included (`--ceiling`, on Actions `FACTORY_MAX_RUN_TOKENS`) | `--ceiling 0` |
| Usage ceiling, across calls of one task | before every agent call | the task's earlier calls in the ledger (`--task-ceiling`). On a laptop the ledger persists, so this spans every call of the task. **On Actions the ledger starts empty in each workflow run** (`FACTORY_MAX_TASK_TOKENS`), so it covers the rounds of one run: a new run for the same ticket, or a rework, starts at zero | `--task-ceiling 0` |
| Circuit breaker | before every agent call; on Actions in the `wip` job | 3 failed calls in a row in the ledger (`--breaker N`); on Actions, 3 failed, cancelled or timed-out `build` jobs in a row on the same commit of the default branch (`FACTORY_BREAKER`), reading up to four pages of the run history. Runs that built nothing neither count nor reset it | a successful call, `uv run python -I factory/stop_controls.py reset --ledger FILE`, or on Actions a new commit on the default branch |
| Repeated-error detector | during a call, every 2 seconds | the same tool error 3 times (`--repeat`): same tool, same text after numbers and ids are blanked. The text is hashed and never shown | `--repeat 0` |

**Where the numbers come from.** The agent's stream is written inside the sandbox, where the agent's own code runs, so any line in it can be forged. The controls are built so a forged number can only make them stricter: token fields must be whole numbers below a fixed bound, the largest value seen per response id is kept (a repeat can raise the count, never lower it), and anything else in the usage numbers of a call under a ceiling is a stop, never a skip. The wrapper's exit code comes from the CLI's own exit status and the last result line. What still bounds a call whatever the stream says is `--max-turns` and `--timeout`, which the wrapper enforces from outside.

A stopped call exits 3 and its container is removed with its work: no patch is made. On Actions a stopped round gives the outcome `stopped`, the ticket gets the `stopped` message, and the run is red, so the breaker counts it. A run kept from starting by the kill switch or the breaker gets the `factory_stopped` message and stays green with a warning: the pipeline did what it is built to do.

The kill switch does not reach the reviewer's model step, which runs outside the sandbox (Module 9's open item). The file `factory/STOP` on the default branch reaches every workflow that runs the agent through `sandbox.sh` (implementer and rework); the variable reaches both as well. Both are read when a job starts, so the switch keeps the **next** run from starting. A build that is already running keeps going until its own timeout: stop it with `gh run cancel RUN_ID`.

Two things to know about the laptop ledger. A call that a control stopped counts as a failure, so pressing the kill switch three times opens the breaker; reset it as in the table. And if a line of `ledger.jsonl` is damaged, every later call is refused (`ledger_unreadable`) rather than guessed at; `reset` only appends and cannot help, so move the file aside (`mv ~/factory/runs/ledger.jsonl ~/factory/runs/ledger.jsonl.bad`) and the next call starts a new one.

## The scorecard

```bash
uv run python -I factory/scorecard.py fetch --repo OWNER/REPO --out snapshot.json --records RECORDS_DIR
uv run python -I factory/scorecard.py report --snapshot snapshot.json --json card.json
```

`fetch` reads with `gh api` GET calls only and keeps numbers, dates and ids. `--records` is a folder of `run-record.json` files from the implementer's artifacts (artifacts expire after 7 days, so copy them out). The measures and their limits are in the script's docstring and in the deep dive. A small sample (fewer than 5) is marked, and a measure with no data says so instead of showing zero.

## The laptop viewer

```bash
docker compose -f observe/compose.yaml up -d
mkdir -p observe/inbox/run-1 && cp ~/factory/m11-runs/1-telemetry/telemetry/*.jsonl observe/inbox/run-1/
open http://127.0.0.1:16686     # Jaeger: service claude-code
docker compose -f observe/compose.yaml down -v   # -v: Jaeger declares a volume for /tmp
```

The inbox is read once, from the beginning, when the collector starts: copy the files in before `up`, or restart the collector after copying.

## Where the checks look

`checks.json` and `deep-dive.checks.json` read your runs from `~/factory/m11-runs` (`M11_RUNS`): the telemetry run's `--out` folder as `1-telemetry`, the repeated-error run's as `2-repeated-error`, and the scorecard's `snapshot.json`. They read the ledger at `~/factory/runs/ledger.jsonl` (`FACTORY_LEDGER`). Use those names when you run the lab, or set the two variables.

## What is not proven, or not done

- **The gateway with a real API key.** Not run: this build had no API key and used none. The stub run shows the budget, the daily cap, the tags and the agent CLI routed through the gateway. `gateway/README.md` has the steps for a real key.
- **The circuit breaker on Actions** was not opened live: it needs three failed builds. Its decision is tested with recorded shapes of the API's answers, and the live runs show the gate reading the real run history (`"stopped": false`). On the laptop it opened live after three stopped calls.
- **The kill switch as a file on the default branch, on Actions,** was not pushed live; the variable was. The same code path reads the file, and a test runs the wrapper with `factory/STOP` in its trusted copy.
- **A stopped run on Actions** (the outcome `stopped`, the red run and its message) is tested, not run live: the live Actions run completed under its ceilings.
- **The gateway's price check** (`prove_budgets.py --check-cost`, run first by `run-agent.sh`) is tested against a stand-in for the proxy's `/model/info` answer, not against a running proxy: it asks for the model's input and output price and refuses unless both are above zero. Compare the prices you set with your provider's page.
- **A few free-text channels remain bounded rather than closed:** a model id, and the few words a pattern allows, can carry a short value. The scan and the collector limit their length and characters.
- **The artifact scan reads JSON Lines files as raw bytes when they are not one JSON document.** That is harmless while the collector re-encodes every value; decode line by line if you add another JSON Lines file.
- **Traces are a beta of the CLI.** Span names and attributes can change between versions; the allow-list then drops new fields until you add them.
- **The usage ceiling is checked every 2 seconds** and a response's tokens arrive whole, so a call can pass the ceiling by up to one response (41,899 against 40,000 in the recorded run).
- **Metrics through the Prometheus page under-counted** in the recorded run (the CLI's counters are delta counters; the page showed fewer cache-read tokens than the file held). Use the events, the spans or the run record for totals.
