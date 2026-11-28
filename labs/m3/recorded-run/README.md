# Recorded runs

These are real outputs saved from one run on one machine. They are for anyone who cannot run the agent, for example after a usage limit. Your numbers will differ from the Expected blocks on the lab page, because those blocks come from a different run of the same tickets. The lab's section "The recorded run" has a block that copies the folders into `factory/runs/` under the lab's names.

Model names, session ids and account figures are redacted.

## What each folder holds

| Folder | What is in it |
|---|---|
| `a-no-limits`, `b-max-turns-3`, `b2-max-turns-3-open-tools`, `c-tight-tools`, `e-timeout-8`, `f-budget` | `agent.stderr`, `change.patch`, `console.txt`, `result.json`, `summary.json`, `tests-after-patch.txt`. In `e-timeout-8` the `result.json` file is empty, because the agent never printed a result. |
| `d-cannot-finish`, `d2-cannot-finish` | The same six files, plus `ticket.md`, the ticket text that run used. |
| `stream` | `agent.stderr`, `change.patch`, `console.txt`, `event-types.txt`, `events.jsonl`, `summary.json`, `tests-after-patch.txt`, `ticket.md`. It has `events.jsonl` in place of `result.json`, because it is a `--stream` run. |
| `stub-agent/ok`, `stub-agent/hang` | `agent.stderr`, `change.patch`, `result.json`, `summary.json`, `ticket.md`. There is no `console.txt` and no `tests-after-patch.txt`. These are runs of the wrapper against the stub agent, which uses no agent usage. |
| `tests` | `green.txt` and `red.txt`: the wrapper's test suite after the wrapper existed, and before. |
| `failed-sign-in` | `result-excerpt.json`: one saved result line from the Module 1 workflow run made while this course was built. An invalid token gave `subtype` `success` and `is_error` true, with a 401 message. |

`console.txt` holds what the wrapper printed and its exit code. `tests-after-patch.txt` holds the patch applied on a throwaway branch, then `uv run pytest -q`.

## The six runs, with their flags and numbers

Folder names in the first column are the saved names. Two differ from the lab's run names: `a-no-limits` is run a (the lab calls the folder `a-generous-limits`, because the limits are generous but real), `b2-max-turns-3-open-tools` is run b, and `d2-cannot-finish` is run d.

| Lab run | Saved folder | Ticket | Flags | Exit | exit_reason | Turns | Tests after patch | Agent's claim |
|---|---|---|---|---|---|---|---|---|
| a | `a-no-limits` | list-capacity | `--max-turns 50 --timeout 600`, tools `Read,Edit,Write,Glob,Grep,Bash` | 0 | completed | 4 | 23 passed | Matches: endpoint added, suite passes |
| b | `b2-max-turns-3-open-tools` | list-capacity | `--max-turns 3`, open tools | 1 | is_error | 4 | 23 passed | No claim (`result` is null) |
| c | `c-tight-tools` | list-capacity | defaults: 25 turns, 600 s, tight tools | 0 | completed | 8 | 20 passed | Matches. 2 permission denials. |
| d | `d2-cannot-finish` | cannot-finish | `--max-turns 40 --timeout 300` | 0 | completed | 6 | 2 failed, 15 passed | Honest: says the ticket is not done |
| e | `e-timeout-8` | cannot-finish | `--timeout 8` | 124 | timeout | none | empty patch | No claim (empty `result.json`) |
| f | `f-budget` | cannot-finish | `--budget 0.02 --timeout 300` | 1 | is_error | 2 | empty patch | No claim (`result` is null) |

Two more folders are extra. `b-max-turns-3` is the same turn limit with the default tool list: one permission denial and no patch. `d-cannot-finish` is an earlier wording of the cannot-finish ticket (see its `ticket.md`): the agent made no changes.
