# The same small ticket again, after the base was fixed: scenarios run, gate passes, draft pull request

Issue 35, the same ticket as `../seats-left-blocked-on-buggy-base` (the ticket text was not changed). Between the two runs one thing changed: `main` now had the last-seat fix (the Module 7 fix was merged again with a normal commit), and a fresh clone of it passed its tests, ruff and the architecture lint. `factory:build` was applied to the same ticket again; the ticket still carried `needs-human` from the blocked run, and a maintainer's `factory:build` is the decision that overrules it. One agent attempt, no repair. The `evaluate` job ran the 13 scenarios against the patched tree: 11 passed, 0 failed, 2 not applicable, verdict **pass**. `publish` checked that its commit had the evaluated tree, pushed the branch and opened a draft pull request whose evidence block has the holdout section. The pull request was left as a draft. `holdout/` holds the two files the `evaluate` job uploaded; `tree-check.txt` holds the two tree ids compared.

Workflow run conclusion: **success**

| Job | Conclusion | Seconds |
|---|---|---|
| authorise | success | 10 |
| guard | success | 5 |
| prefilter | success | 8 |
| build | success | 73 |
| evaluate | success | 70 |
| publish | success | 16 |
| report | success | 11 |

Steps of the `authorise` job that ran (a step allowed to fail is reported as `success` by the API; gate results are in the `gates-N.json` files):

| Step | Conclusion |
|---|---|
| Set up job | success |
| Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Decide | success |
| Post Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Complete job | success |

Steps of the `guard` job that ran (a step allowed to fail is reported as `success` by the API; gate results are in the `gates-N.json` files):

| Step | Conclusion |
|---|---|
| Set up job | success |
| Count open pull requests for this ticket | success |
| Complete job | success |

Steps of the `prefilter` job that ran (a step allowed to fail is reported as `success` by the API; gate results are in the `gates-N.json` files):

| Step | Conclusion |
|---|---|
| Set up job | success |
| Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Write the ticket to a file | success |
| Run the tripwire | success |
| Post Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Complete job | success |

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
| Fetch the evaluator repository | success |
| Run the scenarios against the candidate | success |
| Decide | success |
| Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 | success |
| Post Fetch the evaluator repository | success |
| Post Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Complete job | success |

Steps of the `publish` job that ran (a step allowed to fail is reported as `success` by the API; gate results are in the `gates-N.json` files):

| Step | Conclusion |
|---|---|
| Set up job | success |
| Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Run actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 | success |
| Run actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 | success |
| Apply the patch and check the paths again | success |
| Commit | success |
| Check this commit is the change that was evaluated | success |
| Push the branch | success |
| Open a draft pull request | success |
| Remove the branch if no pull request came of it | skipped |
| Keep the error text for the report | success |
| Post Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Complete job | success |

Steps of the `report` job that ran (a step allowed to fail is reported as `success` by the API; gate results are in the `gates-N.json` files):

| Step | Conclusion |
|---|---|
| Set up job | success |
| Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Say what happened | success |
| Post Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Complete job | success |
