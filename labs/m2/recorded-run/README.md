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
| `part-a-api-output.txt` | The Part A commands and their output, taken on the Module 1 run: who applied the label and when (the trigger), the runner name and operating system image, run length, what survived | All of Part A |
| `collision-run-summaries.txt` | `gh run view --verbose` for both collision runs. One failed at "Commit and push", the other succeeded | "Wait until both finish", "See what went wrong" |
| `collision-failed-step-log.txt` | The log of the failed step: the push is rejected with `fetch first` | "Now the error text of the failed one" |
| `collision-run-results.txt` | The agent's result record for each run: `is_error`, `num_turns`, `duration_ms`, `total_cost_usd`, `permission_denials` (see "Reading the result record" below) | "Now count what the two runs cost" |
| `collision-step-times.txt` | Start and end time of every step of both runs. Compare the time range of "Run the agent" in the first run with the same step in the second: the two ranges overlap, which is the evidence that the runs were in flight together | Timing questions, and "Wait a few seconds and list the runs" |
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
| `proof-branch-log.txt` | `git log origin/factory/issue-7 --oneline -n 3`: the three newest commits on the proof branch | Deep Dive, section 3 |

## Things to look for

- Collision: both runs started the agent and spent turns (`collision-run-results.txt`). Both wrote to branch
  `factory/issue-3`. The run that pushed second was rejected with `fetch first`, and its "Open a draft pull
  request" step was skipped. Which run loses depends on timing: here the run that started first lost.
- Proof: the first run's guard counted `0` open pull requests and `implement` ran. The second run's guard
  counted `1`, so `implement` was skipped, with no steps and no runner (`run-history.txt`).
- Usage: each agent run took 10 to 12 turns and about 16 to 19 seconds of agent time (`duration_ms`), inside
  the limit of 25 turns. A whole run was about a minute, including setup and the queue.
- The skipped job shows no `runner_name` in the Actions API. `gh run view --json jobs` has no runner field at all.

## Reading the result record

`collision-run-results.txt` and `proof-run-result.txt` hold the record the workflow prints after the agent step.

- `total_cost_usd` is the agent client's own estimate for the run. It is not what your plan is charged, and a subscription is not billed per run. Module 11 covers cost.
- `permission_denials` is the number of tool calls the run's allowed-tools list refused. A non-zero number is normal: the agent asked for something outside the list, was refused, and carried on. The count does not say which calls.

## Why this repository has two extra runs and one extra commit

The run-name line in the workflow was first written without quotes. YAML reads a `#` after a space as a comment, so the run title lost its issue number, and the line had to be corrected with a second commit. That is the mistake the Troubleshooting row "The run title reads `demo-implementer for issue` with no number" describes. It left two extra runs in `run-history.txt` (the two titled `demo-implementer for issue`, ids 46120599778 and 46120594173) and one extra commit, "Quote the run name so the issue number is not read as a YAML comment", in `proof-branch-log.txt`. The same correction is why one pair of push hashes in the Part C output does not chain from the one before it. If you quoted the run name the first time, your own output has fewer runs and one commit fewer. The lines were captured as they were and left unedited.
