# Pull request #72: Deliver 00f3168b372f to the cluster

opened 2026-12-02T07:36:31Z, merged 2026-12-02T07:39:12Z, by github-actions[bot]

## Description

Deploys the image built from `00f3168b372feeaa6564b5d6c108b3e1e5b4238a`.

| | |
|---|---|
| Image | `ghcr.io/owner/repo@sha256:aef1d667c299d06a547e4b7fe74f1f602550daa5e3f10bbb3af760f24526b7f3` |
| Platforms | linux/amd64, linux/arm64 |
| Built by | https://github.com/OWNER/REPO/actions/runs/46833916514 |

Merging this pull request is the release decision. Argo CD then rolls the image out as a canary: one pod in four first, and the success-rate analysis decides whether it grows or is rolled back. The rollout watcher reports go or no-go on the pull request of the change. Nothing here merges by itself.


## Diff

```diff
diff --git a/deploy/courseflow/kustomization.yaml b/deploy/courseflow/kustomization.yaml
index 911a30b..264bd93 100644
--- a/deploy/courseflow/kustomization.yaml
+++ b/deploy/courseflow/kustomization.yaml
@@ -8,5 +8,5 @@ resources:
 images:
   # Written by the deliver workflow (factory/set_image.py). Change it by a pull request only.
   - name: courseflow
-    newName: ghcr.io/owner/repo
-    digest: sha256:0000000000000000000000000000000000000000000000000000000000000000
+    newName: ghcr.io/owner/repo
+    digest: sha256:aef1d667c299d06a547e4b7fe74f1f602550daa5e3f10bbb3af760f24526b7f3
```
