Pull request #115 as the workflow opened it (before the promotion). Its later comments are in 03-autonomous-merge/.

# PR #115: Update opentelemetry-api from 1.45.2 to 1.45.3
author: app/github-actions  state: MERGED  merged by: app/github-actions  at: 2026-12-03T09:25:53Z
branch: deps/opentelemetry-api-1.45.3  labels: class:dependency-update, factory:no-chain, autonomy:merged

## Body

Updates `opentelemetry-api` from 1.45.2 to 1.45.3 in `uv.lock`. Nothing else changes.

Recognised as a dependency update, tier **low**: one package we already use, from the default index, a newer plain release with the same dependencies, every file with a sha256 and a wheel. Read the release notes of opentelemetry-api 1.45.3 before you merge it yourself.

Whether this merges without a person is decided by `factory/autonomy.yaml` and the merge policy after every gate has run with the new version installed. Run: https://github.com/OWNER/REPO/actions/runs/47074730039
