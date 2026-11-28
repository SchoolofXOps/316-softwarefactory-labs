# Module 6 worksheet: the same pipeline, four tickets

Copy this file into your `courseflow-factory` repository as `run-comparison-m6.md`, then fill it in.
Replace every fill-in marker (the words in angle brackets) with what you read from your own run folders.
The ticket and check columns are already filled in: they are what the lab tells you to run.

Real runs of the same ticket differ in turns, agent time and file names. If you ran the pipeline yourself,
your own run folders in `factory/runs/` and your own issues are your source. If you copied the recorded
folders, they are your source, and your numbers will not match the blocks on the lab page. Either way, write
what your folders say. Do not copy a number from the page.

Where to read each value (`m6verdict NAME` in the lab prints most of them):

- agent steps: the number of `exec-N.json` files in the run folder.
- repair rounds used: the agent steps minus one.
- turns (`num_turns`) and agent time (`duration_ms`, shown in seconds), one value per round: `m6verdict`, from `exec-N.json`.
- gates failed in round 0: the last part of the `gates-0` line of `m6verdict`. Write "none" when the list is empty.
- run conclusion: `gh run view RUN --json conclusion --jq .conclusion` for your own run, or the table in `recorded-run/RUNS.md`.
- what the ticket held afterwards: the labels of the issue and whether a pull request exists. Your own issue: `gh issue view N --json labels`. Recorded run: `issue-after-run.md` in the folder.

If you skip the optional run d, write `not run` in every cell of its row, so no marker is left.

## Runs

| run | ticket | named check | agent steps | repair rounds used | turns per round | agent seconds per round | gates failed in round 0 | run conclusion | the ticket afterwards |
|---|---|---|---|---|---|---|---|---|---|
| a | `m6-last-seat.md` | `known-bug` | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| b | `m6-repairable.md` | `api-doc-entry` | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| c | `m6-cannot-pass.md` | `initial-migration-note` | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| d | a one-line ticket, turn limit 1 (optional) | none | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |

## Reading across the rows

- Run b: which gate failed in round 0, what its output told the agent to add, and what round 1 changed: <fill in>
- Run c: what the agent changed in each round, what it said instead, and which gate was the only one that failed: <fill in>
- Runs a and c both used the same pipeline. Which of the two concluded `success`, and why that does not mean a pull request was opened: <fill in>
- Turns and agent time of run a against run b, in my own words (one sample each, so no rate): <fill in>
- What a person would do next with the ticket of run c: <fill in>
- The one outcome of this module I would want a person paged for, and why: <fill in>
