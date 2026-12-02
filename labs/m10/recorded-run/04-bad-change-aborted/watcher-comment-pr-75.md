comment by LOGIN at 2026-12-02T07:59:10Z

<!-- rollout-watcher -->
### Rollout watcher: **NO-GO**

- the rollout was aborted (Degraded): RolloutAborted: Rollout aborted update to revision 3: Step-based analysis phase error/failed: Metric "success-rate" assessed Failed due to failed (1) > failureLimit (0)
- analysis courseflow-7cdff5fbc9-3-1 is Failed; measured: 0.625
- success rate 0.624 is below 0.95 over 147 requests

| What was read | Value |
|---|---|
| Rollout phase | Degraded (aborted) |
| Step | 0 of 5 |
| Release (pod-template hash) | `7cdff5fbc9` (stable: `669dd64769`) |
| Image | `ghcr.io/owner/repo@sha256:d946a26c059e2192a83bc9e5b6169ba8b924159c408a6b6a45099c9426823338` |
| Analysis | courseflow-7cdff5fbc9-3-1: Failed |
| Analysis success rates measured | 0.625 |
| Requests to this release, last 10m (Prometheus) | 147 |
| Server errors (5xx), same window | 55.2 |
| Success rate, same window | 0.624 |
| Request lines in the logs / of them 5xx | 0 / 0 |

Thresholds (in code): success rate at least 0.95, at least 50 requests, at most 5% server errors in the logs. Read at 2026-12-02 07:59:08 UTC with a read-only identity.

The watcher only reads and comments. It cannot promote, abort or merge: a person decides.

