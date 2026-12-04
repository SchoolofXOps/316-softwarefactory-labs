# Delivery: the merge of #141 to a canary on the lab cluster

## Runs started by the merge of #141 (efb283f, by a person at 14:09:48)

```
47123547532 deliver push success 2026-12-03T14:09:52Z -> 2026-12-03T14:11:00Z
  image: success
  manifest: success
47123547160 retro after efb283f4696a0105a122646a3f79f63ab1b1d2b2 push success 2026-12-03T14:09:51Z -> 2026-12-03T14:11:57Z
  gate: success
  build: success
  publish: skipped
47123547390 autonomy: check the push for reverts push success 2026-12-03T14:09:51Z -> 2026-12-03T14:09:59Z
  demote: success
  propose: skipped
```

## deliver: the image (both platforms, by digest) and the deploy pull request

```
  platforms: linux/amd64,linux/arm64
pushed ghcr.io/owner/repo@sha256:4a1daf069f374947e5a5fbdebbe0d71effbf7cf76a5996fdf0151a42591b3fa0 for linux/amd64,linux/arm64
efb283f4696a0105a122646a3f79f63ab1b1d2b2 is on origin/main
set_image: deploy/courseflow/kustomization.yaml now names ghcr.io/owner/repo@sha256:4a1daf069f374947e5a5fbdebbe0d71effbf7cf76a5996fdf0151a42591b3fa0
https://github.com/OWNER/REPO/pull/142
```

## Deploy pull request #142 (opened by the Actions bot, merged by a person)

```diff
diff --git a/deploy/courseflow/kustomization.yaml b/deploy/courseflow/kustomization.yaml
index dcc81c5..c1ad0b0 100644
--- a/deploy/courseflow/kustomization.yaml
+++ b/deploy/courseflow/kustomization.yaml
@@ -9,4 +9,4 @@ images:
   # Written by the deliver workflow (factory/set_image.py). Change it by a pull request only.
   - name: courseflow
     newName: ghcr.io/owner/repo
-    digest: sha256:134896f5975024bd6048fdeb4e7441611692fad5606b6274d0bfb5a3012a7eae
+    digest: sha256:4a1daf069f374947e5a5fbdebbe0d71effbf7cf76a5996fdf0151a42591b3fa0
```

```
Deliver efb283f4696a to the cluster | opened by app/github-actions | MERGED as 20ff54151e3953c760482e0cf29ec5fd5f0a8d4d at 2026-12-03T14:12:39Z by LOGIN
```

## Argo CD read the merge from GitHub itself

The repository is public, so `cluster/connect.sh` was given its GitHub URL and no mirror was used:

```
appproject.argoproj.io/courseflow created
application.argoproj.io/courseflow created
connect: Argo CD now follows deploy/courseflow on main of https://github.com/OWNER/REPO.git
```

```
https://github.com/OWNER/REPO.git deploy/courseflow main
Synced Healthy 20ff54151e3953c760482e0cf29ec5fd5f0a8d4d
```

## The rollout, one line per change (sampled every 5 s from the merge of #142 at 14:12:39)

```
14:13:01 app=20ff54151e39 Synced Progressing | Progressing step=0 current=5bf74bdd47 stable=75dcc577cd msg=more replicas need to be updated | 
14:13:06 app=20ff54151e39 Synced Progressing | Progressing step=1 current=5bf74bdd47 stable=75dcc577cd msg=more replicas need to be updated | courseflow-5bf74bdd47-2-1=Running: 
14:13:38 app=20ff54151e39 Synced Progressing | Progressing step=1 current=5bf74bdd47 stable=75dcc577cd msg=more replicas need to be updated | courseflow-5bf74bdd47-2-1=Running:[1], 
14:13:54 app=20ff54151e39 Synced Progressing | Progressing step=1 current=5bf74bdd47 stable=75dcc577cd msg=more replicas need to be updated | courseflow-5bf74bdd47-2-1=Running:[1],[1], 
14:14:16 app=20ff54151e39 Synced Progressing | Progressing step=1 current=5bf74bdd47 stable=75dcc577cd msg=more replicas need to be updated | courseflow-5bf74bdd47-2-1=Running:[1],[1],[1], 
14:14:39 app=20ff54151e39 Synced Progressing | Progressing step=1 current=5bf74bdd47 stable=75dcc577cd msg=more replicas need to be updated | courseflow-5bf74bdd47-2-1=Running:[1],[1],[1],[1], 
14:15:00 app=20ff54151e39 Synced Progressing | Progressing step=2 current=5bf74bdd47 stable=75dcc577cd msg=more replicas need to be updated | courseflow-5bf74bdd47-2-1=Successful:[1],[1],[1],[1],[1], 
14:15:11 app=20ff54151e39 Synced Suspended | Paused step=3 current=5bf74bdd47 stable=75dcc577cd msg=CanaryPauseStep | courseflow-5bf74bdd47-2-1=Successful:[1],[1],[1],[1],[1], 
14:15:39 app=20ff54151e39 Synced Suspended | Progressing step=4 current=5bf74bdd47 stable=75dcc577cd msg=more replicas need to be updated | courseflow-5bf74bdd47-2-1=Successful:[1],[1],[1],[1],[1], 
14:15:44 app=20ff54151e39 Synced Progressing | Progressing step=4 current=5bf74bdd47 stable=75dcc577cd msg=updated replicas are still becoming available | courseflow-5bf74bdd47-2-1=Successful:[1],[1],[1],[1],[1], 
14:15:55 app=20ff54151e39 Synced Healthy | Healthy step=5 current=5bf74bdd47 stable=5bf74bdd47 msg= | courseflow-5bf74bdd47-2-1=Successful:[1],[1],[1],[1],[1], 
14:15:55 promoted
```

## The canary record: the AnalysisRun

```
courseflow-5bf74bdd47-2-1 owned by Rollout phase Successful
  metric success-rate: [1] at 2026-12-03T14:13:34Z, [1] at 2026-12-03T14:13:54Z, [1] at 2026-12-03T14:14:15Z, [1] at 2026-12-03T14:14:37Z, [1] at 2026-12-03T14:14:57Z
```

Saved with `kubectl get analysisrun -o json` as `analysis.json` (what `report.py fetch --canary` reads).

## The rollout watcher's comment on #142

<!-- rollout-watcher -->
### Rollout watcher: **GO**

- every check below passed

| What was read | Value |
|---|---|
| Rollout phase | Healthy |
| Step | 5 of 5 |
| Release (pod-template hash) | `5bf74bdd47` (stable: `5bf74bdd47`) |
| Image | `ghcr.io/owner/repo@sha256:4a1daf069f374947e5a5fbdebbe0d71effbf7cf76a5996fdf0151a42591b3fa0` |
| Analysis | courseflow-5bf74bdd47-2-1: Successful |
| Analysis success rates measured | 1.000, 1.000, 1.000, 1.000, 1.000 |
| Requests to this release, last 10m (Prometheus) | 1134.2 |
| Server errors (5xx), same window | 0 |
| Success rate, same window | 1.000 |
| Request lines in the logs / of them 5xx | 1235 / 0 |

Thresholds (in code): success rate at least 0.95, at least 50 requests, at most 5% server errors in the logs. Read at 2026-12-03 14:16:02 UTC with a read-only identity.

The watcher only reads and comments. It cannot promote, abort or merge: a person decides.

