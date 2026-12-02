# Pull request #77: Revert the release of 8b2956a

opened 2026-12-02T07:59:38Z, merged 2026-12-02T07:59:48Z, by LOGIN

## Description

The canary of #76 failed the success-rate analysis and Argo Rollouts aborted it. This puts the GitOps folder back on the stable image, so Git and the cluster agree again.

## Diff

```diff
diff --git a/deploy/courseflow/kustomization.yaml b/deploy/courseflow/kustomization.yaml
index 32ddcca..af8c0ba 100644
--- a/deploy/courseflow/kustomization.yaml
+++ b/deploy/courseflow/kustomization.yaml
@@ -9,4 +9,4 @@ images:
   # Written by the deliver workflow (factory/set_image.py). Change it by a pull request only.
   - name: courseflow
     newName: ghcr.io/owner/repo
-    digest: sha256:d946a26c059e2192a83bc9e5b6169ba8b924159c408a6b6a45099c9426823338
+    digest: sha256:a73a7a9a57c1bce8c2cb2f0e06caa7cd65c1001a0466d2be121262b37de73719
```
