# The Module 7 gate with no evaluator credential: it fails closed

Issue 30, the Module 4 last-seat ticket with check:known-bug (tier high, so needs-human, applied by a maintainer). The build passed its checks in one attempt. The environment secret EVALUATOR_TOKEN did not exist yet, so the checkout of the evaluator repository ran without a token and failed; no scenario ran, no pull request was opened.

Workflow run conclusion: **failure**

| Job | Conclusion | Seconds |
|---|---|---|
| authorise | success | 10 |
| guard | success | 4 |
| prefilter | success | 9 |
| build | success | 88 |
| evaluate | failure | 11 |
| report | success | 9 |
| publish | skipped | 0 |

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

Steps of the `evaluate` job that ran (a step allowed to fail is reported as `success` by the API; gate results are in the `gates-N.json` files):

| Step | Conclusion |
|---|---|
| Set up job | success |
| Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Run actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 | success |
| Apply the patch and bind the result to it | success |
| Install the candidate's dependencies | success |
| Fetch the evaluator repository | failure |
| Run the scenarios against the candidate | skipped |
| Decide | skipped |
| Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 | success |
| Post Fetch the evaluator repository | success |
| Post Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | skipped |
| Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Complete job | success |
