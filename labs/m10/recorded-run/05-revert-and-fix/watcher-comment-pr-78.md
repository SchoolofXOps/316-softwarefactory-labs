comment by LOGIN at 2026-12-02T08:10:27Z

<!-- rollout-watcher -->
### Rollout watcher: **GO**

- every check below passed

| What was read | Value |
|---|---|
| Rollout phase | Healthy |
| Step | 5 of 5 |
| Release (pod-template hash) | `6784b9d476` (stable: `6784b9d476`) |
| Image | `ghcr.io/owner/repo@sha256:ae8166e159a69043cbc4f02f7bb7785b4c31308bffac9ed4ed7a1d6fdda8bff0` |
| Analysis | courseflow-6784b9d476-5-1: Successful |
| Analysis success rates measured | 1.000, 1.000, 1.000, 1.000, 1.000 |
| Requests to this release, last 10m (Prometheus) | 3635.6 |
| Server errors (5xx), same window | 0 |
| Success rate, same window | 1.000 |
| Request lines in the logs / of them 5xx | 3648 / 0 |

Thresholds (in code): success rate at least 0.95, at least 50 requests, at most 5% server errors in the logs. Read at 2026-12-02 08:10:25 UTC with a read-only identity.

The watcher only reads and comments. It cannot promote, abort or merge: a person decides.

