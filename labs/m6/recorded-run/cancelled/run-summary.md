# A cancelled run (proof d)

`gh run cancel` while the agent step of attempt 0 was running.

Workflow run conclusion: **cancelled**

| Job | Conclusion | Seconds |
|---|---|---|
| authorise | success | 8 |
| guard | success | 3 |
| prefilter | success | 7 |
| build | cancelled | 19 |
| report | success | 11 |
| publish | cancelled | 0 |

Steps of the build job that ran (the API reports a step that was allowed to fail, with `continue-on-error`, as `success`; the gate results are in the `gates-N.json` files):

| Step | Conclusion |
|---|---|
| Set up job | success |
| Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 | success |
| Run astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d | success |
| Install dependencies | success |
| Write the ticket to a file | success |
| Agent, attempt 0 | cancelled |
| Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 | success |
| Complete job | success |
