# Module 7, Part 2: what this folder holds

Three small experiments, each run for real. Numbers are from single sessions on one laptop; they are measurements of these builds, not rates.

## 1. One scenario, many runs

`scenarios/last_seat_one_round.py` is one round of the five-way last-seat race. `evaluator/repeat.py` runs it N times against a build, each run on a new server and a new database, and prints the pass rate with a 95 percent Wilson interval.

| Build | Runs | Passed | Interval |
|---|---|---|---|
| main plus a transaction around check and insert, the fix | 60 | 60 | 0.94 to 1.0 |
| main plus cancel and capacity routes, no transaction (the bug) | 60 | 0 | 0.0 to 0.06 |
| the transaction fix with the capacity check moved out of it (`judge/diffs/d04`) | 60 | 0 | 0.0 to 0.06 |
| the bug, two learners instead of five (`scenarios/last_seat_two_way_one_round.py`) | 40 | 0 | 0.0 to 0.088 |

Raw output: `repeat/out.txt`, `repeat/two-way-buggy.txt`. What this shows: with requests released together from open connections, this race is not intermittent here. The bug lost every round, the fix won every round. What it does not show: a race that is rare. For that, one run proves nothing and the interval is the honest statement ("60 passes in 60 is at least 94 percent").

## 2. A structural check

`lint_structure.py` (tests in `tests/`) flags a mutable container created empty in application code, on an object or at module level: state a restart loses. It was run over the ten diffs of `../judge/diffs/` applied to the same base (`structural-check-on-the-ten-diffs.txt`): it flags `d05` (the in-memory seat count) and nothing else. `d05` passes ruff, the architecture lint and every default test, and is caught by one hidden scenario (a restart) and by this check. It is a rule that is true of this code today, like `factory/lint_arch.py`; it has no way to know a legitimate cache.

## 3. Replay

`replay/diffs/r1..r4` are four frozen diffs, each with one known defect, on the same base as the judge diffs. Each was run through the default checks and the hidden scenarios (`replay/results/`), and shown to the judge with those results (`replay/judge/`).

| Diff | Known defect | Default checks | Hidden scenarios | Gates found it | Judge (with results) |
|---|---|---|---|---|---|
| r1 | cancelled bookings counted against capacity (no cancel route exists in the stand-in, so nothing can show it) | pass | pass (2 not applicable) | no | reject |
| r2 | one idempotency key per learner, not per booking | 1 command fails | 1 scenario fails | yes | reject |
| r3 | `Retry-After` honoured without the 2 second cap | pass | pass | no | reject |
| r4 | confirmation sent before the booking is decided | 2 commands fail | 4 scenarios fail | yes | reject |

The gates found 2 of 4. The judge rejected 4 of 4; for r2 and r4 its reason quotes the failing results it was given, so those two were not independent of the gates. For r1 and r3 it had only the diff and passing results and still gave the right reason. Four diffs, written by the same author as the gates, so not an independent test, is not a basis for a rate. It shows the shape: the defects the gates cannot see are the ones nobody wrote a check for.
