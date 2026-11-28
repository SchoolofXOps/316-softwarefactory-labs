# Module 1 recorded run

A real run of the Module 1 lab, Part B, captured on 2026-11-28. Use it if you cannot run Part B
yourself (no subscription, or a usage limit). Read these files in place of the run page and the
pull request, then fill in the worksheet.

Point-in-time: this is one run. Your run will have other IDs, timestamps, turn counts and code.
The repository name is shown as `<you>/courseflow-factory` and the account name as `<you>`.
In the log, the model name is replaced by `<model>`, and `[...]` marks lines left out (tool
installation and cache output).

Who started the run: the repository owner applied the label `factory:build` to the issue. The owner is
a user with write access, which is what the agent action checks (see the log lines below).

| File | What it is | Lab step it replaces |
|---|---|---|
| `issue.md` | The ticket as filed: issue 1, labeled `factory:build` | Create the issue and label it |
| `run-summary.txt` | `gh run view --verbose` for the run: job `implement` and every step, all passed | Read the run page |
| `step-times.json` | Start and end time of every step of the job, one JSON object per line (name, conclusion, startedAt, completedAt) | The step-times command in the Deep Dive |
| `run-result.json` | The JSON printed by the "Show the run result" step: `is_error`, `terminal_reason`, `num_turns`, `duration_ms`, `permission_denials`, `result` | Print the run result |
| `run-log-excerpt.txt` | The log from the "Run the agent" step to the end of the job. Secrets are masked by GitHub as `***` | Read the run page |
| `pull-request.md` | `gh pr view` for the draft pull request the workflow opened | Read the draft pull request |
| `pull-request.diff` | `gh pr diff` for that pull request: one new route in `app/main.py` and three tests | Read the diff |
| `branch-tests.txt` | The output of the last command of "Read the draft pull request and its diff": fetch the branch, run the default suite (20 passed), run `tests/known_bugs` (1 failed), switch back to `main` | Part B, "Is the last-seat bug fixed?" and worksheet section 5 |

## Things to look for

- `is_error` is `false`, and `num_turns` is well under the limit of 25.
- `permission_denials` is not zero, which means the tool list refused something. The run records the
  count only. The run log does not print which two calls were refused, so those details are not in
  this folder. Module 3 shows how to read them from a run's full output.
- The pull request is a draft, and the diff touches only `app/` and `tests/`.
- `branch-tests.txt`: the default suite passes on the new branch, and the known-bug test still
  fails. That is the answer to worksheet section 5: a green check says nothing about the last-seat bug.

## Where to look in `run-log-excerpt.txt`

Line numbers are for this file as shipped. If they have drifted, the search text beside each one finds the line.

| Lines | Search text | What it shows |
|---|---|---|
| 38 to 41 | `Actor has write access` | The agent action checked the permission of the person who applied the label |
| 55 to 57 | `Installing Claude Code` | The step installs the agent client before the session starts. This is part of the step's wall time and not of `duration_ms` |
| 69 to 89 | `SDK options` | The limits the run used: `maxTurns` and `allowedTools` |
| 97 to 112 | `"type": "result"` | The agent's own result record, with `permission_denials_count` |
| 140 to 149 | `Show the run result` | The JSON object the lab reads |
| 157 to 158 | `20 passed` | The workflow's own test step ("Tests must pass") |
