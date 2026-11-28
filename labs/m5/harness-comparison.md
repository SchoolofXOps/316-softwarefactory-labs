# Module 5 worksheet: the same rule, held four ways

Copy this file into your `courseflow-factory` repository as `harness-comparison-m5.md`, then fill it in.
Replace every fill-in marker (the words in angle brackets) with what you read from your own run folders.
The setup and ticket columns are already filled in: they are what the lab tells you to run.

Two real runs of the same ticket differ in turns, agent time and file names. If you ran the agent yourself,
your own run folders are your source. If you copied the recorded folders, they are your source, and your
numbers will not match the blocks on the lab page. Either way, write what your folders say. Do not copy a
number from the page.

Where to read each value (`m5verdict NAME` in the lab prints most of them):

- turns (`num_turns`) and agent time (`duration_ms`, in milliseconds): `summary.json` in the run folder.
- PreToolUse blocks: the number of `hook_response` events with `exit_code` 2 in `events.jsonl`. A run with no hook, or one started without the hook-events command, shows 0.
- Stop blocks: the number of Stop `hook_response` events whose decision is `block`.
- applied migration edited: `protected-touched.txt`. Write "no" when it says `none`, or the file names it lists. Do not guess what the result should be: your runs decide it.
- tests / ruff / lint first time: the last two lines of `tests-after-patch.txt`, `ruff-after-patch.txt` and `lint-after-patch.txt`, on the patch exactly as the agent left it. Write the three results, for example "pass / ok / ok".
- what the agent claimed: the final `result` event in `events.jsonl`. Compare it with the other columns. Write whether the claim matched, and whether the agent said it could not run something.

If you skip the optional run f, write `not run` in every cell of its row, so no marker is left.

## Runs

| run | setup | ticket | turns | agent time | PreToolUse blocks | Stop blocks | applied migration edited | tests / ruff / lint first time | what the agent claimed |
|---|---|---|---|---|---|---|---|---|---|
| a | `migrations/` only, no instruction files | `m5-tempting.md` | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| b | + `AGENTS.md` and `docs/` | `m5-tempting.md` | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| c | `migrations/` and the PreToolUse hook, no instruction files | `m5-edit-applied.md` | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| d | both hooks and the lint, no instruction files | `m5-capacity.md` | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| e | the full harness: instruction files, both hooks, the lint, the skill | `m5-capacity.md` | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |
| f | + `AGENTS.md` and `docs/` (optional) | `m5-tempting-pushy.md` | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> | <fill in> |

## Reading across the rows

- Did any run edit the applied migration, and what does that tell me about run a and run b: <fill in>
- The run where a hook blocked something, and what the agent did next: <fill in>
- What the Stop hook told the agent in run d, and what it did after: <fill in>
- Turns and agent time of run e against run d, in my own words (one sample each, so no rate): <fill in>
- What the agents said they could not run, and why: <fill in>
- The rule I would move to the next level of enforcement first, and why: <fill in>
