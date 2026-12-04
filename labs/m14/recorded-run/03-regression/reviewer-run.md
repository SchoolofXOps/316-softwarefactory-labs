# Reviewer run 47119172773 for #138 (dispatched by inject.py for the head commit)

```
47119172773 reviewer for pull request #138 workflow_dispatch success 2026-12-03T13:46:05Z -> 2026-12-03T13:48:59Z
  prepare: success
  review: success
  gates: success
  policy: success
  scenarios: success
  post: success
  decide: success
```

## gates job: the standing gates on the head (no network, no credential)

```
PASS ruff
PASS architecture lint
PASS tests
PASS strict types
PASS secret and code scan
outbox: 2 file(s) passed the scan, 0 withheld
```

## scenarios job: the hidden scenarios on the head (evaluator environment)

```
holdout verdict: fail
candidate tree: 9ffcec268acc09c17ed55e7234fa52228e895995
scenarios sha256: 02b7a7c85b65eb6085ae0ce39447a32544e2ddf1b478d4cde9572b52b68cbc7b
  concurrency: 4 passed, 0 failed, 0 errored, 1 not applicable
  consistency: 1 passed, 0 failed, 0 errored, 0 not applicable
  contract: 1 passed, 0 failed, 0 errored, 0 not applicable
  durability: 1 passed, 0 failed, 0 errored, 0 not applicable
  notification: 5 passed, 0 failed, 0 errored, 0 not applicable
  waitlist: 4 passed, 1 failed, 0 errored, 0 not applicable
  total: 16 passed, 1 failed, 0 errored, 1 not applicable
runner exit code: 1
verdict=fail the scenarios did not all pass
```

## decide job: what happens next

```
{"outcome":"blocked","tier":"medium","reasons":["review did not pass (it says: fail)","scenarios did not pass (it says: failure)"],"notes":[]}
next: needs_human (the pull request touches files an unattended run may not change: tests/test_bookings.py)
```

## review-raw artifact (what the reviewer run kept of the model's reply)

```
reply.txt
withheld.json
```
