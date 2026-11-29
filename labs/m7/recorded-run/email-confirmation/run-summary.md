# The email-confirmation ticket, delivered through the Module 6 pipeline

Issue 28, admitted as `factory:ready` (tier medium), then `factory:build`. One agent attempt, no repair. This run used the Module 6 workflow: the Module 7 gate did not exist yet. The pull request was merged by a person after its tests were run on the branch.

Workflow run conclusion: **success**

| Job | Conclusion | Seconds |
|---|---|---|
| authorise | success | 10 |
| guard | success | 2 |
| prefilter | success | 10 |
| build | success | 90 |
| publish | success | 13 |
| report | success | 10 |

Steps of the `build` job that ran (a step allowed to fail is reported as `success` by the API; gate results are in the `gates-N.json` files):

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
| Agent, repair round 1 of 2 | skipped |
| Check the agent's result, repair round 1 | skipped |
| Check the changed paths, repair round 1 | skipped |
| Gates, repair round 1 | skipped |
| Agent, repair round 2 of 2 | skipped |
| Check the agent's result, repair round 2 | skipped |
| Check the changed paths, repair round 2 | skipped |
| Gates, repair round 2 | skipped |
| Name the outcome | success |
| Write the evidence block | success |
| Make the patch | success |
| Save the attempt | skipped |
| Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 | success |
| Fail the run when the agent reported an error | skipped |
| Post Agent, attempt 0 | success |
| Post Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Complete job | success |
