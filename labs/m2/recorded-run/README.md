# Module 2 recorded run

A real run of the Module 2 lab, captured on 2026-11-28: Part A on the Module 1 run, then Part C twice
over, the collision (before the fix) and the guarded proof (after the fix). Use it if you cannot run Part C
yourself (no subscription, or a usage limit). Read these files in place of the run pages and the
command output.

Point-in-time: this is one set of runs. Yours will have other run ids, timestamps, turn counts and code.
The repository is shown as `<you>/courseflow-factory` and the account as `<you>`. The model name is
`<model>` wherever it would appear (none of these files print it). The issue numbers are 3 (the collision
issue) and 7 (the proof issue); pull requests 4 and 8 belong to them. Issue 1 and pull request 2 are the
Module 1 ones. Issue and pull request numbers share one sequence.

## What each file is

| File | What it is | Lab step it replaces |
|---|---|---|
| `part-a-api-output.txt` | The Part A commands and their output, taken on the Module 1 run: trigger, runner, run length, what survived | All of Part A |
| `collision-run-summaries.txt` | `gh run view --verbose` for both collision runs. One failed at "Commit and push", the other succeeded | "Wait until both finish", "See what went wrong" |
| `collision-failed-step-log.txt` | The log of the failed step: the push is rejected with `fetch first` | "Now the error text of the failed one" |
| `collision-run-results.txt` | The agent's result record for each run: `is_error`, `num_turns`, `duration_ms`, `permission_denials` | "Now count what the two runs cost" |
| `collision-step-times.txt` | Start and end time of every step of both runs | Timing questions |
| `collision-pull-requests.txt` | The open pull requests after the collision: one new draft for issue 3, plus the Module 1 one | "Check what is on the git host" |
| `proof-queue-snapshot.txt` | The two runs ten seconds after the label events: one `in_progress`, one `pending` | "Look at the runs right away" |
| `proof-run-summaries.txt` | `gh run view --verbose` for the first run (guard and implement both ran) and the second (guard ran, `implement` skipped) | "Wait for both to finish" |
| `proof-guard-log.txt` | The guard's output line in each run: `0` open pull requests, then `1` | "The guard prints what it saw" |
| `proof-step-times.txt` | Start and end time of every step of both proof runs. The skipped job has no steps | Timing questions |
| `proof-run-result.txt` | The agent's result record for the one proof run that started the agent | Usage |
| `proof-run-list.txt` | The two proof runs with `displayTitle` (`demo-implementer for issue #N`), status and conclusion | The run name |
| `proof-issue-events.txt` | The issue's events: `labeled`, `unlabeled`, `labeled` | Deep Dive, "Where durable state belongs" |
| `proof-issue.md`, `proof-pull-request.md`, `proof-pull-request.diff` | The proof ticket, the draft pull request the workflow opened, and its diff: one route and three tests | "Confirm there is exactly one draft pull request" |
| `run-history.txt` | Run lengths and the runner name of each job, with `no runner` for the skipped jobs | Deep Dive, section 2 |

## Things to look for

- Collision: both runs started the agent and spent turns (`collision-run-results.txt`). Both wrote to branch
  `factory/issue-3`. The run that pushed second was rejected with `fetch first`, and its "Open a draft pull
  request" step was skipped. Which run loses depends on timing: here the run that started first lost.
- Proof: the first run's guard counted `0` open pull requests and `implement` ran. The second run's guard
  counted `1`, so `implement` was skipped, with no steps and no runner (`run-history.txt`).
- Usage: each agent run took 10 to 12 turns and about 16 to 19 seconds of agent time (`duration_ms`), inside
  the limit of 25 turns. A whole run was about a minute, including setup and the queue.
- The skipped job shows no `runner_name` in the Actions API. `gh run view --json jobs` has no runner field at all.
