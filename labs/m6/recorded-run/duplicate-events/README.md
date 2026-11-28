# Duplicate label events (proof c)

Issue 12 (the last-seat ticket) had a run in flight. While it ran, `factory:build` was removed and applied again, twice.

1. After the first re-application the new run was `pending` and the first still `in_progress` (`after-first-duplicate.json`).
2. After the second re-application the first duplicate had been `cancelled` while still pending, and a newer one took its place (`after-second-duplicate.json`). GitHub keeps one pending run per concurrency group.
3. When the in-flight run finished and the draft pull request existed, the remaining pending run started, passed `authorise`, and stopped at `guard` (see `duplicate-after-pr/`): no agent step, no new comment.
