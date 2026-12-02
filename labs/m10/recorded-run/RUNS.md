# Module 10 runs

Every run of the recorded path, in order, on 2026-12-02 (times UTC). No step of this module runs an agent: the deliver workflow builds and opens pull requests, and the rollout watcher decides in code.

## The path

| # | What ran | Where | Result | Numbers | Files |
|---|---|---|---|---|---|
| 1 | `cluster/create.sh` | laptop | cluster `factory-m10` with Argo CD v3.6.3 (core), Argo Rollouts v1.10.2, Prometheus v3.16.0 and the watcher's identity | about 180 s | `01-cluster/create.txt` |
| 2 | Push of the Module 10 overlay to `main`, then `deliver.yml` run 46833916514 | GitHub Actions | image for linux/amd64 and linux/arm64 pushed; deploy pull request #72 opened | run 62 s: `image` 47 s, `manifest` 10 s | `02-first-release/` |
| 3 | Merge of #72, `cluster/connect.sh` | GitHub, laptop | Argo CD `Synced Healthy`; four pods of the first release; no canary steps on a first release | | `01-cluster/connect.txt`, `verify-after-sync.txt` |
| 4 | `cluster/load.sh start` | cluster | about 20 requests a second | 200 requests per 10 s, 0 errors | `01-cluster/load-*.txt` |
| 5 | Merge of #73 (seats left), `deliver.yml` run 46835412641 | GitHub Actions | deploy pull request #74 | run 68 s: `image` 52 s, `manifest` 10 s | `03-good-change/` |
| 6 | Merge of #74: the canary | cluster | 25 %, analysis Successful (5 of 5 measurements, each 1), 50 %, 30 s pause, 100 % | canary step 07:50:06, fully promoted 07:52:42; analysis decided 110 s after it started | `03-good-change/rollout-timeline.txt` |
| 7 | `rollout_watcher.py --pr 73 --post` | laptop | **GO** comment on #73 | about 1412 requests to the release in 10 min, 0 server errors; 1436 request lines in the logs, 0 of them 5xx | `03-good-change/watcher-*` |
| 8 | Merge of #75 (list cache; every test passes on a laptop), `deliver.yml` run 46836459111 | GitHub Actions | deploy pull request #76 | run 73 s: `image` 59 s, `manifest` 8 s | `04-bad-change-aborted/` |
| 9 | Merge of #76: the canary | cluster | analysis **Failed** on its first measurement; rollout **aborted**; stable pods back to 4 of 4; Argo CD `Synced Degraded` | measured success rate 0.625; canary step 07:57:45, aborted by 07:58:16; the load script saw 20, 24 and 23 server errors in three windows of 200 requests | `04-bad-change-aborted/rollout-timeline.txt`, `load-during-canary.txt`, `rollout-events.txt` |
| 10 | `rollout_watcher.py --pr 75 --post` | laptop | **NO-GO** comment on #75 | success rate 0.624 over 147 requests; about 55 server errors (Prometheus extrapolates within the window); the canary pod was gone, so 0 log lines | `04-bad-change-aborted/watcher-*` |
| 11 | Merge of #77 (revert of #76) | GitHub, cluster | rollout `Healthy` on the stable pods, with no canary steps | Argo CD `Synced Healthy` about 70 s after the merge (one poll interval) | `05-revert-and-fix/rollback-timeline.txt` |
| 12 | Merge of #78 (revert of #75), `deliver.yml` run 46837579724, merge of #79 | GitHub Actions, cluster | canary of the reverted code: analysis Successful, promoted | run 80 s: `image` 63 s, `manifest` 10 s; canary step 08:05:46, promoted 08:08:09 | `05-revert-and-fix/` |
| 13 | `rollout_watcher.py --pr 78 --post` | laptop | **GO** comment on #78 | 0 server errors | `05-revert-and-fix/watcher-*` |
| 14 | `cluster/load.sh stop`, `cluster/teardown.sh` | laptop | cluster deleted; scratch files removed | | `06-teardown/` |

## Checks that were run alongside

| What | Result | Files |
|---|---|---|
| The watcher's identity tries to pause, abort, scale, delete pods, retarget Argo CD, create a ConfigMap, read secrets and POST to Prometheus | all eight refused with `Forbidden`; the watcher refuses to run with the admin identity | `01-cluster/watcher-identity-live-tests.txt` |
| `cluster/verify.sh` after the first sync | all checks passed, including a real patch of the rollout refused | `01-cluster/verify-after-sync.txt` |
| The node pulls the private package itself | `401 Unauthorized` | `registry/node-pull-private-package.txt` |
| Memory with the load running | the lab's kind node 2.43 GiB of the engine's 7.74 GiB; the pods' working sets add up to 1700 MiB | `01-cluster/memory.txt` |
| Deep-dive experiments, second session on a fresh cluster | pass Successful, fail Failed after one measurement, no data Inconclusive, lenient no data Successful | `07-deep-dive-analysis/` |

## Not shown here

- `scan.yml` was started for each deploy pull request (#72, #74, #76, #79), which the workflow opened with its own token. Each of those runs ended `failure` with no job run. The pull requests that a person opened (#73, #75, #77, #78) ran it normally.
- A HOLD verdict did not occur on the recorded path; the watcher's tests cover it.
