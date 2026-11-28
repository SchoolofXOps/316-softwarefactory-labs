# A timeout

The repository variable for the build job's time limit was set to 1 minute for this run only. The run ends `cancelled`; the report job tells it from a user cancel by the build job's own start and end times.

Workflow run conclusion: **cancelled**

| Job | Conclusion | Seconds |
|---|---|---|
| authorise | success | 8 |
| guard | success | 5 |
| prefilter | success | 8 |
| build | cancelled | 65 |
| report | success | 15 |
| publish | skipped | 0 |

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
