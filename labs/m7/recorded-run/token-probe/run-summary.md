# Which job can read the evaluator token

The throw-away workflow of Part D (`probe-evaluator-token.yml`), started by hand with `gh workflow run`. Two jobs, each printing only the length of `EVALUATOR_TOKEN` as the job sees it. The value is never printed. No agent.

Workflow run conclusion: **success**

| Job | Environment | Conclusion | Seconds | Length of the token the job saw |
|---|---|---|---|---|
| without-environment | none | success | 2 | 0 |
| with-environment | `evaluator` | success | 4 | greater than 0 (the length of the secret; the recorded run printed a two-digit number) |

The secret is an environment secret of `evaluator`, not a repository secret. The job that does not name the environment gets an empty string. The check that this run was made by `gh run view --log | grep -o 'token_length_[a-z_]*=[0-9][0-9]*'` is in `log-excerpt.txt`.

A first version of that `grep` matched `token_length_with_environment=` in the echoed command line of each step as well, and printed four lines. The page now uses the pattern that needs at least one digit.
