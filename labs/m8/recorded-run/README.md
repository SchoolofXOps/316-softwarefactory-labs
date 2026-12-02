# Recorded runs of Module 8

Real runs of the Module 8 lab, one folder each. Read them when you cannot run the agent yourself, or when you want to check your own run against a real one.

**Start with `RUNS.md`.** It is the one table of every run in this folder and in `../deep-dive/recorded/`, with what each run left behind and what the table does not support.

| Folder | What it is |
|---|---|
| `docs-pr-ready-for-human-merge` | A docs-only pull request through the reviewer: the verdict, the statuses, the policy comment. Run 1 shows the `decide` job skipped because `scenarios` was skipped; run 2 is the same commit after the fix. |
| `booking-pr-fail-then-rework-then-pass` | A planted defect in booking code: a failing review, a rework round that pushed one commit, a passing review. Two failed attempts between them are kept, with the reasons. |
| `workflow-pr-needs-a-code-owner` | A change to a workflow file: the review passes and the policy says it needs a code owner. Two earlier runs show the description check blocking it for the wrong reason; the description check you install has the corrected rule. |
| `cap-pr-two-scripted-rounds` | The same defect on a branch that already has two rework commits (made by hand): the guard hands it to a person. |
| `factory-pr-36-through-the-pipeline` | A pull request the Module 7 factory opened, read by the reviewer for the first time. |
| `wip-limit-refuses-a-build` | The review queue's limit refusing a build: no agent step, one comment on the ticket. |
| `second-walk-docs-pr`, `second-walk-booking-pr`, `second-walk-workflow-pr`, `second-walk-cap-pr`, `second-walk-wip-limit-refuses-a-build` | The lab walked a second time, with the final workflows and the commands as the page writes them: the same four pull requests and the queue limit. The booking chain (review, rework, review) ran with no hand in it; the workflow pull request shows a major finding, `needs-human` and what it takes to leave it. |
| `first-live-queue-reading` | `queue_stats.py` read from the real repository. |

Each run folder holds `run.json` (the jobs and their results), the artifacts the run uploaded (`review-input/` with the diff, the description and the static facts; `verdict/`; `gates/`; the public part of the scenario result; `review-raw/` with the reviewer's reply and a slim execution file; a run of the current workflow uploads `reply.txt` only), the pull request's comments as they stand now, and the commit statuses. The hidden scenarios themselves are never here.

These are single runs, in one repository, at one moment. Turns and times will differ when you run the same pull request. The saved files hide the repository name, the account, the run ids and session ids; the pull request numbers are kept because the comments refer to them.
