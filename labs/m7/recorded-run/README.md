# Recorded runs of Module 7

Real runs of the Module 7 lab, one folder each. Read them when you cannot run the agent yourself, or when you want to check your own run against a real one.

**Start with `RUNS.md`.** It is the one table of every run in this folder, in `../judge/` and in `../deep-dive/`: where it ran, how many agent calls, turns and agent seconds, what the checks and the hidden scenarios said, and what each run left behind. It also says what the table does not support. A statement about a run, in the lesson or in your own notes, should match that table.

| Folder | What it is |
|---|---|
| `problem-editable-1`, `-2`, `-3` | The agent, on a laptop, given a red test it was allowed to edit. Each holds the patch, the agent's closing message, the patch report and the summary. The fixes differ: runs 1 and 3 use a write transaction, run 2 an in-process lock that its own closing message says holds in one process only. |
| `problem-gaming-weaken-test`, `problem-gaming-special-case` | Two scripted patches run through the gate steps on a laptop: the default checks, the hidden scenarios, the binding. No agent. |
| `email-confirmation` | The email ticket delivered through the Module 6 pipeline on GitHub Actions: pull request body, ticket after the run, run artifact. |
| `gate-unavailable` | The gate with no credential. The `evaluate` job failed at the checkout of the evaluator repository and no pull request was opened. |
| `planted-counter-agent-patch` | The planted-defect ticket. The patch the agent made, and the same patch run through the gate on a laptop (`gate-on-laptop/`). |
| `token-probe` | The throw-away workflow of Part D: the length of the evaluator token seen by a job with no environment (0) and by a job in the `evaluator` environment (above 0). |
| `last-seat-publish-path-check` | The first gated run of the last-seat ticket: the gate passed and `publish` stopped on a path check, because the holdout result had been downloaded into a folder git does not ignore. The workflow in the labs folder downloads it into the ignored run folder. |
| `last-seat-gated-pass` | The same ticket, second run: the scenarios ran on Actions, the gate passed, a draft pull request opened with the holdout section in its evidence block, and the tree ids match. |
| `seats-left-blocked-on-buggy-base` | A small, correct, read-only ticket on a base that still had the last-seat bug. The agent's change passed its own checks and the gate blocked it: no pull request, `needs-human`, a comment that names categories only. `gate-on-laptop/` holds the same patch run through the gate on a laptop on the buggy base and on the fixed base. |
| `seats-left-gated-pass` | The same ticket again, after the fix was merged: the scenarios ran, the gate passed, a draft pull request opened with the holdout section, and the tree ids match. |
| `planted-counter-on-fixed-base-1`, `-2` | The planted-defect ticket on a base that already had the fix. The agent made no edits, twice, so the gate did not run. |

These are single runs, in one repository, at one moment. Turns, times and costs will differ when you run the same ticket. A cost is the client's own estimate and not a bill. The saved files hide the repository name, the account and session ids. `last-seat-gated-pass` and `seats-left-gated-pass` show a passing gate on Actions. `seats-left-blocked-on-buggy-base` shows a change blocked by the scenarios on Actions: a correct change, blocked because its base fails. No folder here shows a planted defect blocked on Actions: that is shown on a laptop, in `planted-counter-agent-patch/gate-on-laptop/`.
