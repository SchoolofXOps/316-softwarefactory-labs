# Module 3 worksheet: compare six agent runs

Copy this file into your `courseflow-factory` repository as `run-comparison-m3.md`, then fill it in.
Replace every fill-in marker (the words in angle brackets) with what you read from your own run. The
limits column is already filled in: it is the flags the lab gives you.

Two real runs of the same ticket differ in turns, test counts and files changed. If you ran the agent yourself, your own run folders are your source. If you copied the recorded folders, they are your source, and your numbers will not match the blocks on the lab page. Either way, write what your folders say.

Where to read each value:

- exit code: the `exit=` line the lab prints after each run, or the `exit=` line in `console.txt` of a recorded folder. It is also the wrapper's own exit code: 0 completed, 1 `is_error` or no result, 124 timeout, 2 refused to start.
- exit_reason, turns (`num_turns`), agent time (`duration_ms`, in milliseconds), permission denials (`permission_denials`, a list: count its items): `summary.json` in the run folder. A value of `null` means "none".
- tests after patch: apply `change.patch` on a throwaway branch and run `uv run pytest -q`, or read the last line of `tests-after-patch.txt` in a recorded folder. Write the last line, for example "all passed", "2 failed", or "empty patch".
- did the agent's claim match the work: the claim is the `.result` field of `result.json`. Compare it with the tests after the patch. Write "yes" or "no" and a few words why. When `.result` is `null` or the file is empty, as in runs b, e and f of the recorded runs, write "no claim".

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
