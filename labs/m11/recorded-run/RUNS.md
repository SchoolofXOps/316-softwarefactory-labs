# What each recorded run showed

One table for every run in this folder. Use it to check a statement about these runs, in the lesson or in your own notes, against what the files hold.

These are single runs at one moment, in one repository. Turns, times, tokens and the client's cost estimates will differ when you run the same thing. Nothing here is a rate. A run that the table says "was refused" never reached the model.

## How to read the columns

- **Where** is `laptop` (`sandbox/sandbox.sh agent`, in a container on an isolated internal network), `Actions` (a hosted runner) or `no agent` (a script with no model).
- **Agent calls** counts calls that reached the model. `0` means none did.
- **Tokens** is every token the API reported for the call, cache reads included, from the CLI's result message or, for a call that was killed, from its stream. **Turns** is the CLI's `num_turns`.
- **What stopped or checked what** names the control or check that acted. A control is listed only if a run or a test hit it.

## Laptop

| Folder | Ticket | Agent calls | Turns | Tokens | What stopped or checked what | What happened |
|---|---|---|---|---|---|---|
| `01-laptop-telemetry-run` | add a route list to `docs/api.md`, run the tests once | 1 | 9 | 160,407 (148,358 cache reads) | Nothing stopped it. **Telemetry**: one trace, 1 interaction, 7 model requests, 7 tool spans, 5 tool executions (2 Bash calls were rejected by the tool list); the allow-list scan found 0 keys outside it; the run's tokens and reported cost in the telemetry equal the CLI's own result. **Proxy**: 3 tunnels to the model host, nothing else. **Viewer**: Jaeger showed the same 27 spans as one trace. | Exit 0 after 40 s; a patch of the docs file (not applied). The client's estimate: 0.07. The patch also held a formatting change to a file under `gateway/`, which the Module 9 path check would refuse as a policy path. |
| `02-laptop-repeated-error` | run a test file that does not exist, up to five times | 1 | not recorded (killed) | 59,732 (stream) | **Repeated-error detector**: the same Bash error 3 times. | Stopped after 12 s, exit 3. The agent had already asked for a 4th try. The trace has no `claude_code.interaction` span: the root span is written when the interaction ends, and this one never ended. |
| `03-laptop-kill-switch`, before | the route-list ticket | 0 | none | none | **Kill switch** (`~/factory/STOP`), before the call. | Refused in under a second, exit 2. No container was started. |
| `03-laptop-kill-switch`, during | run the test suite three times | 1 | not recorded (killed) | 39,621 (stream) | **Kill switch**, set 15 s into the call. | The wrapper returned 2 s after the file appeared; stopped after 11 s, exit 3. |
| `04-laptop-usage-ceiling-and-breaker`, ceiling | the route-list ticket, `--ceiling 40000` | 1 | not recorded (killed) | 41,899 (stream) | **Usage ceiling, per call**. | Stopped after 6 s, exit 3, at 41,899 tokens: the check runs every 2 s and a response's tokens arrive whole, so the call passed the ceiling by part of one response. |
| `04-laptop-usage-ceiling-and-breaker`, breaker | the route-list ticket, a new task | 0 | none | none | **Circuit breaker**: three stopped calls in a row in the ledger. | Refused, exit 2. `stop_controls.py reset` closed it. |
| `04-laptop-usage-ceiling-and-breaker`, task ceiling | the ceiling's task again, `--task-ceiling 40000` | 0 | none | none | **Usage ceiling, per task**: the task's earlier call had used 41,899. | Refused, exit 2. |

## GitHub Actions

| Folder | Ticket | Agent calls | Turns | Tokens | What stopped or checked what | What happened |
|---|---|---|---|---|---|---|
| `05-actions-kill-switch` (run 46905243801) | the route-list ticket, as an issue | 0 | none | none | **Kill switch**: the repository variable, read in the `wip` job. | `build`, `evaluate`, `publish`, `review` skipped. The ticket got the "factory is stopped" comment. The run is green, as designed. |
| `06-actions-telemetry-run` (run 46905582386) | the same ticket, after the variable was deleted | 1 | 7 | 86,414 (78,292 cache reads) | Gate: clear, read from the real run history. **Telemetry** in the sandbox: 4 model requests, 5 tool calls; the allow-list check found 0 keys outside it; the **outbox** passed 18 files and withheld none. **Run record** and **ledger** in the artifact. Proxy: 3 tunnels to the model host, nothing else. Gates and holdout as in Module 9. | Draft pull request opened. The client's estimate: 0.04. |
| `06-actions-telemetry-run`, reviewer (run 46906624805) | that pull request | 1 | not recorded | not recorded | Reviewer: pass, 0 of 0 findings. Policy checks from the default branch: pass. Scenarios skipped for a docs-only change. | "Ready for human merge". Not merged; closed after the recording. |

## No agent

| Folder | What ran | What it showed |
|---|---|---|
| `07-scorecard` | `scorecard.py fetch` (GET calls only) and `report`, on the recording's repository | Gate first-pass yield 13 of 19 runs; review wait medians by group; 8 rework rounds, all on people's pull requests; ticket-to-merge lead time on 2 merged factory pull requests (a small sample); no deploy pull request named a factory merge; revert rates with no data (every merge younger than 7 days) and 4 reverted so far; usage per merged factory pull request from 2 merges, with 4 escalated runs that left no usage on GitHub. |
| `08-gateway-stub` | `prove_budgets.py` (run budget 0.05, daily cap 0.08) and `run-agent.sh` against the stub; the prices are made up | Run key 1: three requests of 0.02 accepted, the fourth refused (`422`, "Budget has been exceeded", current cost 0.06): the check is made before a request, so the last accepted one passed the budget. Run key 2 had budget left and was refused after one request by the team's daily cap. The stub received only the accepted requests (4). Spend by tag: task-7 0.06 in 3 requests, task-8 0.02 in 1. The agent CLI, through the gateway with a virtual key, finished in 1 turn; its own estimate for that request was 0.008, the gateway charged 0.02 for it (task-9): the gateway's number is the one that enforces. |
