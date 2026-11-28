# A failed push

A branch `factory/issue-N` with unrelated history was on the remote before the run, as if left behind by an earlier attempt whose pull request was closed.

Workflow run conclusion: **failure**

| Job | Conclusion | Seconds |
|---|---|---|
| authorise | success | 11 |
| guard | success | 4 |
| prefilter | success | 10 |
| build | success | 50 |
| publish | failure | 9 |
| report | success | 13 |

Steps of the build job that ran (the API reports a step that was allowed to fail, with `continue-on-error`, as `success`; the gate results are in the `gates-N.json` files):

| Step | Conclusion |
|---|---|
| Set up job | success |
| Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Install dependencies | success |
| Write the ticket to a file | success |
| Agent, attempt 0 | success |
| Check the agent's result, attempt 0 | success |
| Check the changed paths, attempt 0 | success |
| Gates, attempt 0 | success |
| Name the outcome | success |
| Write the evidence block | success |
| Make the patch | success |
| Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 | success |
| Complete job | success |
