# Module 10: Delivery, GitOps, progressive rollouts and rollback (lab assets)

Copy the pieces into your own repository. Paths below are inside this folder; the right-hand column is where each goes. Module 10 is an overlay on Module 9: only files that are new or changed are here. Everything here was run against a real repository and a real kind cluster; `recorded-run/` holds what those runs produced, and `recorded-run/RUNS.md` is the one table of them.

| Here | Goes to | What it is |
|---|---|---|
| `app/metrics.py` | `app/` | The counter behind a `/metrics` endpoint in the Prometheus text format, with no new dependency: one counter, `courseflow_http_requests_total`, by method (one of seven, or `other`), route template and status. `/metrics` and `/healthz` are not counted. The middleware that counts and logs every request lives in `metrics.py`, which is a policy file (see "Who reports the canary's success rate"). Your own `app/main.py` is not replaced: `factory/wire_metrics.py` edits it (see below). |
| `tests/test_metrics.py` | `tests/` | Tests for the counter. |
| `Dockerfile`, `.dockerignore` | repository root | The app image, with both base images pinned by digest. The `.dockerignore` is an allow-list: everything is left out of the build, then only what the Dockerfile copies is let in, so a later `COPY . .` cannot ship `.env`, `.git` or `factory/`. Both replace the earlier ones. |
| `deploy/courseflow/` | `deploy/courseflow/` | The GitOps folder Argo CD reads: CourseFlow as an Argo Rollouts `Rollout` (four pods; canary steps 25 %, analysis, 50 %, a 30-second pause, 100 %; scratch volumes with a size limit), its `Service`, and the `AnalysisTemplate` `success-rate`, a Prometheus query over the new pods only. `kustomization.yaml` names the image by digest; the deliver workflow writes that line. |
| `deploy/argocd/` | `deploy/argocd/` | The Argo CD `Application` (automated sync, prune, self-heal) and a narrow `AppProject`: one repository, one namespace, three kinds, nothing cluster-wide. |
| `github/workflows/deliver.yml` | `.github/workflows/` | On a push to `main` that changes the app: build the image for `linux/amd64` and `linux/arm64` (the QEMU and BuildKit images the build actions start are pinned by digest too), push it to `ghcr.io` with the job's own token, then open a pull request that changes one line pair in `deploy/courseflow/kustomization.yaml`. No agent and no agent credential. A manual run builds only when it is started on the default branch, and the pull request is opened only for a commit that is part of that branch. Merging that pull request is the release decision. |
| `factory/wire_metrics.py` | `factory/` | Run once from the repository root: replaces the Module 5 request-logging middleware in your own `app/main.py` with `counter = request_metrics.install(app)`, adds the `/metrics` route and the two imports, and changes nothing else (code an agent added in Module 7 stays). It finds its places by text every repository has, stops before writing if one is missing, and a second run changes nothing. Tests: `factory/tests/test_wire_metrics.py`, with `main_fixtures.py`. |
| `factory/set_image.py` | `factory/` | Writes the image name and digest into the kustomization, and refuses a tag, a name that is not `ghcr.io/` plus your own repository (`--repository OWNER/REPO`), or a file whose shape has changed. |
| `factory/rollout_watcher.py` | `factory/` | Runs on your laptop. Reads the rollout, its analysis, Prometheus and the pods' logs with a read-only identity, decides GO, NO-GO or HOLD by thresholds in code, and adds one comment to a pull request. It refuses to run with an identity that can write, writes only cleaned text into the comment, and says GO only for the image digest you name with `--digest`. |
| `factory/protected_paths.py`, `factory/supply_chain_check.py`, `factory/permissions-allowlist.json` | `factory/` | Changed copies: `deploy/`, `cluster/`, `app/metrics.py` and `app/logs.py` are policy files (an agent's patch may not touch them); `images` also checks the app `Dockerfile`; `pins` also checks the images that an action starts from its inputs (`image:`, `driver-opts: image=`); the two deliver jobs are reviewed entries. |
| `factory/tests/test_m10_*.py`, `test_set_image.py`, `test_rollout_watcher.py` | `factory/tests/` | Tests for the workflow's rules, the policy changes, the manifest writer and the watcher. |
| `cluster/` | `cluster/` | One kind cluster, `factory-m10`, through its own kubeconfig file: `create.sh`, `verify.sh`, `connect.sh`, `load.sh`, `watcher-kubeconfig.sh`, `teardown.sh`, all sourcing `lib.sh`; `versions.env`, the one pinned list; `namespaces.yaml`, the `courseflow` and `load` namespaces with Pod Security `restricted`; `prometheus.yaml`; `watcher-rbac.yaml`; `load.py`; and `tests/`. |
| `changes/apply_change.py` | run from your repository root | `apply_change.py good` (the seats-left ticket: `GET /api/workshops/seats-left`, with its tests) and `apply_change.py bad` (the workshop-list cache: passes every test on a laptop, in the cluster it answers 500). Edits `app/main.py` by anchors instead of a patch, so it works on your own file; refuses a second run. Course-side tests: `changes/tests/test_apply_change.py` (run from this folder with the project's pytest; they are not copied to your repository). |
| `deep-dive/m10/` | `deep-dive/m10/` | How an analysis run decides, measured; and what a production release needs beyond this lab. |
| `recorded-run/` | | One folder per real run and `RUNS.md`. |

## Before you start

1. Check the cluster tools: `bash labs/tools/probe.sh --cluster` (kind and kubectl). Nothing else is installed: `kubectl kustomize` renders the GitOps folder, and the Argo Rollouts kubectl plugin is not needed.
2. Your repository is public, so Argo CD reads it from GitHub with no credential. Your container package is a different matter: GitHub creates a new package as **private**, and a package linked to a repository "inherits the access permissions (but not the visibility)" of that repository (https://docs.github.com/en/packages/learn-github-packages/configuring-a-packages-access-control-and-visibility). After the first deliver run, open the package's settings on GitHub and make it public, so the cluster can pull it without a credential. The same page warns: "Once you make a package public, you cannot make it private again." The lab never puts a registry credential into the cluster. Making a package public publishes **every** version in it, including any image a manual run built, so look at the package's versions first.
3. The deliver workflow opens pull requests with the job's own token, which needs the repository setting that lets GitHub Actions create pull requests. The Module 6 implementer already needed it.

## Your other clusters are safe

Most laptops that take this course already run a cluster for other work. Every script in `cluster/`:

- uses one cluster name, `factory-m10`, fixed in `lib.sh` and never read from the environment;
- writes and reads its own kubeconfig file in the lab's scratch folder (`M10_SCRATCH`, default `~/factory/m10-scratch`), never `~/.kube/config`, and never changes your current context;
- makes that scratch folder private with `chmod 700`, so it refuses any folder that is not strictly inside `M10_SCRATCH_BASE` (default `~/factory`): not your home folder, not `/`, not a path with `..` or a link that leads out;
- names that file and the context `kind-factory-m10` on every kubectl call;
- refuses to run if that file holds any other context, or if the context's server is not the address kind reports for `factory-m10`;
- deletes only `factory-m10` at teardown.

`cluster/tests/test_cluster_guard.py` runs the real scripts against fake `kind` and `kubectl` programs and proves each refusal.

## Run the tests

```bash
uv run python -m pytest tests factory/tests cluster/tests -q
uv run ruff check
actionlint .github/workflows/*.yml
uv run python factory/permissions_check.py
uv run python factory/supply_chain_check.py pins
uv run python factory/supply_chain_check.py images
```

`cluster/tests/test_live_cluster.py` skips itself until the lab cluster exists; run it again after `cluster/create.sh` and the first sync.

## The path through the lab

1. Copy the overlay, run `factory/wire_metrics.py`, then `cluster/create.sh`. Run `cluster/verify.sh` after the first sync (Part B, step 4 of the lab); before it there is no rollout to check.
2. Commit the overlay and push it to `main`. `deliver.yml` builds the first image and opens a "Deliver ..." pull request. Make the package public (see above), merge that pull request, then `cluster/connect.sh https://github.com/OWNER/REPO.git`. Argo CD syncs the first release with no canary steps: there is nothing older to compare with.
3. `cluster/load.sh start` (about 20 requests a second, inside the cluster).
4. Run `changes/apply_change.py good` on a branch, open a pull request, merge it. Merge the deploy pull request that follows. Watch the canary: one pod in four, the analysis, then two in four, then all four.
5. Run the watcher and post its comment on the change's pull request:

```bash
cluster/watcher-kubeconfig.sh      # a new two-hour token for the read-only identity
uv run python factory/rollout_watcher.py --digest sha256:... --repo OWNER/REPO --pr N --post --wait 300
```

6. Run `changes/apply_change.py bad` on a branch, merge it, merge its deploy pull request. The analysis fails, the rollout aborts and the stable pods take all the traffic again. Run the watcher on that pull request: NO-GO, with the numbers.
7. Make Git and the cluster agree again: revert the deploy pull request (the cluster returns to the stable image at once, with no canary steps), then revert the change itself and ship the revert like any other change.
8. `cluster/load.sh stop`, then `cluster/teardown.sh`.

## Who reports the canary's success rate

The analysis and the watcher both read numbers that the **release itself** produces: its own `/metrics` and its own JSON request log. A release that stopped counting 5xx answers, or stopped logging them, would pass its own analysis. That is why `app/metrics.py` and `app/logs.py` are policy files, and why the middleware that counts and logs every request lives in `metrics.py` and not in `main.py`: an agent's change may not touch them, and a person reviews any change that does.

This is a protection for the lab, not a measurement from outside. A real production setup measures the success rate where the release cannot change it: at the ingress or the service mesh, which count every response before the application can hide one, and with a probe that calls the service like a user. The load generator here (`cluster/load.py`) already counts the status codes it receives; exporting them would be the nearest step.

## What the watcher can and cannot do

It reads the `Rollout`, its `AnalysisRun`s, pods and their logs in `courseflow`, and sends GET requests to the one Prometheus service through the API server. It cannot create, update, patch or delete anything: no promote, no abort, no scale, no change to Argo CD. `cluster/verify.sh` asks the API server, then tries real writes (creating a ConfigMap, and patching the rollout once it exists), and both are refused. Its only GitHub command is `gh pr comment`, which uses your own `gh` login on the laptop. That login can do more than comment; the watcher's code does not. A real team would give it a token that can only write pull-request comments.

Text that comes from the cluster (a controller's message, the image string) is cleaned before it goes into the comment: one line, no `@mention`, no `#`, backtick, `|`, `<` or `>`, at most 200 characters. GO needs `--digest`: without it the watcher can say NO-GO or HOLD but never GO, and `--post` refuses to run, because a GO for "whatever is live" could be posted on any pull request.

The verdict is computed in code: success rate at least 0.95 over at least 50 requests, at most 5 % server errors in the logs, and for GO a fully promoted, healthy rollout of the image you asked about, whose analysis succeeded. Anything else that is not a failure is HOLD.

## Pod Security and what the Argo CD project does not check

The `AppProject` limits which kinds Argo CD applies (a `Rollout`, an `AnalysisTemplate`, a `Service`). It does not look inside them. Two things do. The `courseflow` and `load` namespaces carry the Pod Security labels `enforce`, `warn` and `audit` at `restricted` (`cluster/namespaces.yaml`), so the API server refuses a pod that is privileged, mounts a host path, uses the host's network or PID space, or runs as root, whatever a merged `deploy/` change asks for. And a test allows only the `prometheus` analysis provider in `deploy/`: a `job` metric would make the rollout controller, not Argo CD, create a Job, and a `web` metric would make it send HTTP requests to any address. Neither replaces reading the diff of a deploy pull request.

## Known limits

- **A deploy pull request gets no trusted check after it opens.** The workflow checks that it changed only the kustomization, but the bot-opened pull request starts no `reviewer` run, `scan.yml` ends with no job run, and anyone with write access can push more commits to `deliver/<sha>` afterwards. Read the diff (two lines) before you merge. A ruleset that lets only the Actions bot push to `deliver/**` closes the last gap.
- **Concurrency can drop a queued build.** The workflow runs one at a time and does not cancel a run in progress, but when a third run queues behind a pending one, GitHub cancels the pending one. A merged commit can then have no image and no deploy pull request. Push another change to `app/`, or start the workflow on the default branch, to build the current commit.
- **An older deploy pull request merged after a newer one is a downgrade.** Each deploy pull request names one digest and nothing orders them. Close the older ones when a newer one opens, and check the digest against the commit you mean to release.

## What is not proven, or not done

- Read `recorded-run/README.md` for how the recorded run differs from yours: the recording repository's package was private, so the node could not pull it (`401 Unauthorized`), and Argo CD read the same commits from a copy of the repository served inside the cluster.
- The analysis checks one signal, the share of server errors. Latency, saturation and business signals are not checked; see the deep dive.
- Each pod has its own SQLite file, so the four pods do not share bookings. A real service needs one database and migrations that both releases can run against.
- With no traffic router, traffic follows the number of pods: 25 % means one pod of four, and nothing finer.
- `scan.yml` is started for the deploy pull requests that the workflow opens, and in the recorded run it ended with no job run. Those pull requests change only `deploy/`; read the diff before you merge.
