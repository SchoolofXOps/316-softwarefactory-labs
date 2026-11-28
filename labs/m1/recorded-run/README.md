# Module 1 recorded run

A real run of the Module 1 lab, Part B, captured on 2026-11-28. Use it if you cannot run Part B
yourself (no subscription, or a usage limit). Read these files in place of the run page and the
pull request, then fill in the worksheet.

Point-in-time: this is one run. Your run will have other IDs, timestamps, turn counts and code.
The repository name is shown as `<you>/courseflow-factory` and the account name as `<you>`.

| File | What it is | Lab step it replaces |
|---|---|---|
| `issue.md` | The ticket as filed: issue 1, labeled `factory:build` | Create the issue and label it |
| `run-summary.txt` | `gh run view --verbose` for the run: job `implement` and every step, all passed | Read the run page |
| `run-result.json` | The JSON printed by the "Show the run result" step: `is_error`, `terminal_reason`, `num_turns`, `duration_ms`, `permission_denials`, `result` | Print the run result |
| `run-log-excerpt.txt` | The log from the "Run the agent" step to the end of the job. Secrets are masked by GitHub as `***` | Read the run page |
| `pull-request.md` | `gh pr view` for the draft pull request the workflow opened | Read the draft pull request |
| `pull-request.diff` | `gh pr diff` for that pull request: one new route in `app/main.py` and three tests | Read the diff |

Things to look for: `is_error` is `false`; `num_turns` is well under the limit of 25;
`permission_denials` is not zero, which means the tool list refused something; the pull request is
a draft; the diff touches only `app/` and `tests/`.
