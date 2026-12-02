# Pull request #76: Deliver 8b2956a808ae to the cluster

opened 2026-12-02T07:55:03Z, merged 2026-12-02T07:56:06Z, by github-actions[bot]

## Description

Deploys the image built from `8b2956a808aed21bd6269dbdcc34d91e0bddbe41` (merged in #75).

| | |
|---|---|
| Image | `ghcr.io/owner/repo@sha256:d946a26c059e2192a83bc9e5b6169ba8b924159c408a6b6a45099c9426823338` |
| Platforms | linux/amd64, linux/arm64 |
| Built by | https://github.com/OWNER/REPO/actions/runs/46836459111 |

Merging this pull request is the release decision. Argo CD then rolls the image out as a canary: one pod in four first, and the success-rate analysis decides whether it grows or is rolled back. The rollout watcher reports go or no-go on the pull request of the change. Nothing here merges by itself.


## Diff

```diff
diff --git a/deploy/courseflow/kustomization.yaml b/deploy/courseflow/kustomization.yaml
index af8c0ba..32ddcca 100644
--- a/deploy/courseflow/kustomization.yaml
+++ b/deploy/courseflow/kustomization.yaml
@@ -9,4 +9,4 @@ images:
   # Written by the deliver workflow (factory/set_image.py). Change it by a pull request only.
   - name: courseflow
     newName: ghcr.io/owner/repo
-    digest: sha256:a73a7a9a57c1bce8c2cb2f0e06caa7cd65c1001a0466d2be121262b37de73719
+    digest: sha256:d946a26c059e2192a83bc9e5b6169ba8b924159c408a6b6a45099c9426823338
```
