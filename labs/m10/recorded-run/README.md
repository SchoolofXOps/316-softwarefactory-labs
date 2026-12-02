# Module 10 recorded run

One real run of the whole lab path, on one laptop (arm64, Docker Engine 29) and GitHub-hosted runners: the lab cluster created, the first release synced by Argo CD, a good change rolled out as a canary and promoted, a bad change aborted by its analysis and rolled back, both reverted in Git, and the cluster torn down. `RUNS.md` is the one table of what ran. Use these files when a step will not run for you, or to compare with what you see.

Every value here is from one run. Times, digests, pod names, pod-template hashes, pull request numbers and counts will differ on your machine.

## How this recording differs from your run

- **The package was private.** The recording's repository is private, so its container package was too, and the lab cluster had no credential to pull it. `registry/node-pull-private-package.txt` shows the node trying and getting `401 Unauthorized`. For the recording, the exact image the deliver workflow pushed (both platforms, same digest) was pulled on the laptop and loaded into the kind node, so `NAME@DIGEST` resolved there without a pull; the pod events say "already present on machine". Your package is public after the one setting in the README, and the node pulls it itself.
- **Argo CD read a copy of the repository inside the cluster.** For the same reason, Argo CD read the same commits from a small git server inside the lab cluster (`http://gitmirror.gitmirror.svc.cluster.local/...` in `01-cluster/connect.txt` and the pod list in `01-cluster/memory.txt`), updated after each merge on GitHub. Your Application reads `https://github.com/OWNER/REPO.git` directly.
- Everything else is what the lab's own files did: `deliver.yml` on GitHub, `cluster/*.sh` with the lab's kubeconfig, the Rollout and analysis in the cluster, and `factory/rollout_watcher.py` with the read-only identity.

## Redactions

The same in every file: the repository is `OWNER/REPO` (lower case `owner/repo` in image names), GitHub logins are `LOGIN`, and local folders are `~` or `~/factory/m10-scratch`. In `01-cluster/memory.txt` two containers of other projects on the same machine are described, not named. The deliver logs are extracts: the lines that show the platforms, the pushed digest, the manifest change, the branch and the pull request. Nothing else was changed.

## Folders

| Folder | What is in it |
|---|---|
| `01-cluster/` | `create.sh` output (about three minutes), `connect.sh`, `verify.sh` after the first sync, the load script starting and its first summaries, memory with the load running, and the live tests that the watcher's identity is refused every write (`watcher-identity-live-tests.txt`). |
| `02-first-release/` | The first deliver run (image for both platforms, the manifest pull request #72). Merged; Argo CD synced the first release with no canary steps. |
| `03-good-change/` | Pull request #73 (the seats-left change), its deliver run, deploy pull request #74, the rollout every 10 seconds (`rollout-timeline.txt`: one pod in four, five measurements of 1, two in four, the pause, four in four), and the watcher's GO comment. |
| `04-bad-change-aborted/` | Pull request #75 (the list cache) with its tests passing on a laptop, its deliver run, deploy pull request #76, the rollout aborting on the first measurement (0.625), the controller's events, what the load script saw meanwhile, all three analysis runs as JSON with `analysis-report.txt`, Argo CD reporting `Synced Degraded`, and the watcher's NO-GO comment. |
| `05-revert-and-fix/` | Pull request #77 reverts the deploy change: the rollout returns to the stable pods with no canary steps (`rollback-timeline.txt`). Pull request #78 reverts the change itself; its deliver run and deploy pull request #79 roll it out as a canary that passes; the watcher's GO comment; the final rollout, analysis runs and Argo CD state. |
| `06-teardown/` | `load.sh stop` and `teardown.sh`. Afterwards no lab cluster, container, network, volume or image was left, and the laptop's own kubeconfig was unchanged. |
| `07-deep-dive-analysis/` | The four experiment runs of the deep dive, as JSON and through `analysis_report.py`. Recorded in a second session on a fresh lab cluster. |
| `registry/` | The node's attempt to pull the private package. |
