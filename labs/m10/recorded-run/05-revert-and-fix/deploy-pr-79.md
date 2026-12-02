# Pull request #79: Deliver aa578d5d808b to the cluster

opened 2026-12-02T08:02:56Z, merged 2026-12-02T08:04:27Z, by github-actions[bot]

## Description

Deploys the image built from `aa578d5d808b4ffe0a182fd0d422cd2cbf49e28b` (merged in #78).

| | |
|---|---|
| Image | `ghcr.io/owner/repo@sha256:ae8166e159a69043cbc4f02f7bb7785b4c31308bffac9ed4ed7a1d6fdda8bff0` |
| Platforms | linux/amd64, linux/arm64 |
| Built by | https://github.com/OWNER/REPO/actions/runs/46837579724 |

Merging this pull request is the release decision. Argo CD then rolls the image out as a canary: one pod in four first, and the success-rate analysis decides whether it grows or is rolled back. The rollout watcher reports go or no-go on the pull request of the change. Nothing here merges by itself.


## Diff

```diff
diff --git a/deploy/courseflow/kustomization.yaml b/deploy/courseflow/kustomization.yaml
index af8c0ba..b6f286a 100644
--- a/deploy/courseflow/kustomization.yaml
+++ b/deploy/courseflow/kustomization.yaml
@@ -9,4 +9,4 @@ images:
   # Written by the deliver workflow (factory/set_image.py). Change it by a pull request only.
   - name: courseflow
     newName: ghcr.io/owner/repo
-    digest: sha256:a73a7a9a57c1bce8c2cb2f0e06caa7cd65c1001a0466d2be121262b37de73719
+    digest: sha256:ae8166e159a69043cbc4f02f7bb7785b4c31308bffac9ed4ed7a1d6fdda8bff0
```
