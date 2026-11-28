# The last-seat ticket, end to end (proof a)

Issue labelled `check:known-bug`, then `factory:build` by a maintainer on a ticket that admission had held (`needs-human`, tier high). One agent attempt, no repair.

Workflow run conclusion: **success**

| Job | Conclusion | Seconds |
|---|---|---|
| authorise | success | 9 |
| guard | success | 4 |
| prefilter | success | 8 |
| build | success | 71 |
| publish | success | 16 |
| report | success | 14 |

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
