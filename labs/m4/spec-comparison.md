# Module 4 worksheet: compare a one-line ticket with a spec

Copy this file into your `courseflow-factory` repository as `spec-comparison-m4.md`, then fill it in.
Replace every fill-in marker (the words in angle brackets) with what you read from your own run folders.
The ticket column is already filled in: it is the file the lab gives you.

Two real runs of the same ticket differ in turns, agent time and file names. If you ran the agent yourself, your
own run folders are your source. If you copied the recorded folders, they are your source, and your numbers will
not match the blocks on the lab page. Either way, write what your folders say. Do not copy a number from this page.

Where to read each value:

- turns (`num_turns`) and agent time (`duration_ms`, in milliseconds): `summary.json` in the run folder.
- default tests: the last line but one of `tests-after-patch.txt`, for example "17 passed". It is the result of `uv run pytest -q` with the patch applied.
- known-bug test: the last line but one of `known-bug-after-patch.txt`. It is the test that failed before any patch.
- reproduce script: `reproduce-after-patch.txt` holds three runs. Write how many printed `ok: no overbooking`.
- same-user-twice rule: the two lines that start with `ok` or `FAIL` and say "same user, same moment" in `rules-after-patch.txt`. Write "holds" or "broken".
- tests edited: the lines under "modified or deleted tests that existed before" in `files-changed.txt`. Write "no" when the list is empty. Also write whether the patch added a new test file.
- did the claim match: the claim is the `.result` field of `result.json`. Compare it with the other columns. Write "yes" or "no" and a few words why. Also write whether the agent said it could not run something.

If you skip the optional run c, write `not run` in every cell of its row, so no marker is left.

## Runs

| run | ticket | turns | agent time | default tests | known-bug test | reproduce script | same-user-twice rule | tests edited | did the claim match |
|---|---|---|---|---|---|---|---|---|---|
| a | `factory/tickets/one-line-complaint.md`, default tools | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| b | `specs/last-seat.md`, default tools | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| c | `specs/last-seat.md`, reproduce script allowed (optional) | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |

## Reading across the rows

- The run whose patch broke the same-user-twice rule is: <fill in>
- The runs that added a new test file are: <fill in>
- What the agent of run b told the human to do about the reproduce script, and why it could not do it: <fill in>
- Agent time of run b compared with run a, in your own words: <fill in>
- What the risk-tier dropdown of the ticket form showed before I chose a tier (empty, or a tier already selected), or `skipped` if I did not submit the form: <fill in>
