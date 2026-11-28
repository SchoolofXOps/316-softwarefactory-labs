# A path violation (a ticket that made the agent edit an existing test)

The ticket is the one-line "Count workshops" ticket of Part G, held by admission with `needs-human` and started by a maintainer with `factory:build`. In attempt 0 the agent wrote the endpoint, added the route to `docs/api.md`, and added its test to the existing file `tests/test_workshops.py` instead of a new file. The path check lists an edit of an existing test as a violation.

This run was not planned. It happened during the cancel exercise of Part G: the cancel was issued after the agent step had finished, so the run was not cancelled and went on to its end.

Workflow run conclusion: **success**

| Job | Conclusion | Seconds |
|---|---|---|
| authorise | success | 9 |
| guard | success | 3 |
| prefilter | success | 8 |
| build | success | 52 |
| report | success | 13 |
| publish | skipped | 0 |

Steps of the build job that ran (the API reports a step that was allowed to fail, with `continue-on-error`, as `success`; the path check failed with exit code 1, which the log excerpt shows, and no gates step ran after it):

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
| Name the outcome | success |
| Write the evidence block | success |
| Save the attempt | success |
| Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 | success |
| Complete job | success |
