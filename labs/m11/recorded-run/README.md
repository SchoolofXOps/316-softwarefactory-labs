# Module 11 recorded run

Real runs of this module's files: four agent calls on a laptop through the sandbox wrapper, two workflow runs on GitHub-hosted runners (one stopped by the kill switch before any agent, one full run with its review), the scorecard against the recording's repository, the laptop viewer, and the optional gateway against a local stub. `RUNS.md` is the one table of what ran. Use these files when a step will not run for you, or to compare with what you see.

Every value here is from one run. Times, token counts, the client's cost estimates, run ids and pull request numbers will differ on your machine. Nothing here is a rate.

## How this recording differs from your run

- **The laptop calls ran on two working commits of this module's files** (`LOCAL_COMMIT` in the ledger lines), before four later changes: the wrapper stopped trying to make a patch from a killed container (after call 2, which is why its output has two lines of git noise and the later calls do not), the telemetry scan also checks span links, the viewer's collector uses the component names its version does not call deprecated, and the scorecard counts rework in every pull request. The wrapper's controls behaved the same before and after.
- **The scorecard ran against the recording's repository,** which went through Modules 1 to 10 in a few days. Every merge is younger than 7 days, so the windowed revert rates have no data yet; "reverted so far" counts four.
- **The gateway ran against a stub of the model API,** with made-up prices, because the recording used no API key. See `gateway/README.md` for the real-key steps, which were not run.

## Redactions

The same in every file: the repository is `OWNER/REPO`; local folders are `~` or `~/factory/m11`; every model id (in the ledger, the run record, the telemetry and the CLI's own messages) is `MODEL_ID`; any key, or the visible end of one, is `[key]`. The raw execution files (the whole conversation) are not here: the ledger, the run record, `stop.json` and the telemetry hold numbers, ids and fixed words only. The workflow log is an extract of the lines named in `log-extract.txt`.

## Folders

| Folder | What is in it |
|---|---|
| `01-laptop-telemetry-run/` | A complete call with `--telemetry`: the wrapper's output, the ledger line, the patch (not applied), the telemetry files, `telemetry.py scan`, `trace` and `summary`, the proxy log in one line per destination, and the laptop viewer showing the same trace in Jaeger (`viewer-live.txt`). |
| `02-laptop-repeated-error/` | A ticket that asks the agent to run a command that cannot pass, up to five times. The wrapper stopped it on the third identical error. `stop.json`, the ledger line, and the trace of a killed run. |
| `03-laptop-kill-switch/` | The kill switch before a call (refused, no container started) and during a call (`touch ~/factory/STOP` 15 seconds in; the wrapper stopped the container within its 2-second check). |
| `04-laptop-usage-ceiling-and-breaker/` | A call stopped by a 40,000-token ceiling; then, with three stopped calls in a row in the ledger, the breaker refused the next call; `stop_controls.py reset`; and the task ceiling refusing a second round of the same task. The whole ledger of the four calls. |
| `05-actions-kill-switch/` | Workflow run with the repository variable `FACTORY_KILL_SWITCH=on`: the `wip` job's gate output, the jobs (build skipped), and the ticket comment. No agent ran. |
| `06-actions-telemetry-run/` | The full implementer run with the variable deleted: the gate saying clear, the agent in the sandbox with telemetry, the run record, the ledger, the telemetry (it passed the allow-list check and the outbox scan), the evidence block, the patch, the trace, and the reviewer's run on the draft pull request it opened. |
| `07-scorecard/` | `scorecard.py report` and its JSON for the recording's repository, with the one run record from folder 06. |
| `08-gateway-stub/` | `gateway/prove_budgets.py` and `gateway/run-agent.sh` against the stub: requests per key until refused, the gateway's refusal text, spend per key, team and task tag, the stub's count of the requests that reached it, and the agent CLI's result through the gateway. |
