# Pull request #74: Deliver f1df81a0f4fc to the cluster

opened 2026-12-02T07:47:28Z, merged 2026-12-02T07:48:55Z, by github-actions[bot]

## Description

Deploys the image built from `f1df81a0f4fc1a42106b3b4fb2bc4a667225e409` (merged in #73).

| | |
|---|---|
| Image | `ghcr.io/owner/repo@sha256:a73a7a9a57c1bce8c2cb2f0e06caa7cd65c1001a0466d2be121262b37de73719` |
| Platforms | linux/amd64, linux/arm64 |
| Built by | https://github.com/OWNER/REPO/actions/runs/46835412641 |

Merging this pull request is the release decision. Argo CD then rolls the image out as a canary: one pod in four first, and the success-rate analysis decides whether it grows or is rolled back. The rollout watcher reports go or no-go on the pull request of the change. Nothing here merges by itself.


## Diff

```diff
diff --git a/deploy/courseflow/kustomization.yaml b/deploy/courseflow/kustomization.yaml
index 264bd93..af8c0ba 100644
--- a/deploy/courseflow/kustomization.yaml
+++ b/deploy/courseflow/kustomization.yaml
@@ -9,4 +9,4 @@ images:
   # Written by the deliver workflow (factory/set_image.py). Change it by a pull request only.
   - name: courseflow
     newName: ghcr.io/owner/repo
-    digest: sha256:aef1d667c299d06a547e4b7fe74f1f602550daa5e3f10bbb3af760f24526b7f3
+    digest: sha256:a73a7a9a57c1bce8c2cb2f0e06caa7cd65c1001a0466d2be121262b37de73719
```
