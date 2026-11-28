# Module 3 worksheet: compare six agent runs

Copy this file into your `courseflow-factory` repository as `run-comparison-m3.md`, then fill it in.
Replace every fill-in marker (the words in angle brackets) with what you read from your own run. The
limits column is already filled in: it is the flags the lab gives you.

Where to read each value:

- exit code: the `exit=` line the lab prints after each run. It is also the wrapper's own exit code: 0 completed, 1 `is_error` or no result, 124 timeout, 2 refused to start.
- exit_reason, turns, agent time (`duration_ms`, in milliseconds), permission denials: `summary.json` in the run folder.
- tests after patch: apply `change.patch` on a throwaway branch and run `uv run pytest -q`. Write the last line, for example "all passed", "2 failed", or "empty patch".
- did the agent's claim match the work: read `result` in `result.json` (the agent's claim, if any) and compare it with the tests after the patch. Write "yes", "no", or "no claim", and a few words why.

## Runs

| run | limits | exit code | exit_reason | turns | agent time | permission denials | tests after patch | did the agent's claim match the work |
|---|---|---|---|---|---|---|---|---|
| a | `--max-turns 50 --timeout 600`, open tools | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| b | `--max-turns 3`, open tools | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| c | defaults: 25 turns, 600 s, tight tools | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| d | `--max-turns 40 --timeout 300`, cannot-finish ticket | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| e | `--timeout 8`, cannot-finish ticket | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| f | `--budget 0.02 --timeout 300`, cannot-finish ticket | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |

A run that timed out has no result, so its turns and agent time are "none". Write "none", not a number.

## Reading across the rows

- The run whose agent hit its turn limit and still left a working patch is: <fill in>
- The run with exit code 0 whose work is not done is: <fill in>
- The one stop that is enforced from outside the agent is: <fill in>
- In the budget run, the estimate at the stop compared with the cap was: <fill in>
