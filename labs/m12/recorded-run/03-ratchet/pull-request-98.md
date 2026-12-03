# #98: Ratchet: app/notifications.py passes mypy --strict

Draft: True
Opened by: app/github-actions
Labels: factory:ratchet, factory:no-chain
Files: app/notifications.py (+3 -2), factory/strict-exceptions.txt (+0 -1)

## Description

The ratchet took `app/notifications.py` off `factory/strict-exceptions.txt` and made it pass `mypy --strict`.

Checked before this was opened: the patch changes only that file (in place, at most 80 lines), trusted code took the name off the list and the list only shrank, and every standing gate passed on a clean export with no network: ruff, the architecture lint, the tests, strict types, and the secret and code scan.

A person reviews and merges it. The factory never merges, dispatches no review for it, and does not rework it. Run: https://github.com/OWNER/REPO/actions/runs/47040043926

```text
=== PASS tests ===
$ pytest -q
........................................                                 [100%]
40 passed in 4.48s

=== PASS strict types ===
$ python -I /trusted/factory/typecheck.py check
strict types: ok (3 strict, 5 on the exception list)

=== PASS secret and code scan ===
$ python3 -I factory/scan_gate.py (trusted copy, on the host)
scan_gate: clean: 2 files, 0 findings, 0 scanner errors```

