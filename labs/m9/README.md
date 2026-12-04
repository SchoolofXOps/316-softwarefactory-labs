# Module 9: Factory security, sandboxes, egress control and credentials (lab assets)

Copy the pieces into your own repository. Paths below are inside this folder; the right-hand column is where each goes. Everything here was run against a real repository; `recorded-run/` holds what those runs produced and `recorded-run/RUNS.md` is the one table of them. Module 9 is an overlay on Module 8: only files that are new or changed are here.

| Here | Goes to | What it is |
|---|---|---|
| `sandbox/` | `sandbox/` | The sandbox: `sandbox.sh` (`agent`: a container on an isolated internal network with one allowlisting proxy, which returns a patch and applies nothing; `nonet`: a container with no network, for the checks that run the agent's code; it needs Docker Engine 28 or newer), the proxy's rules, pinned images, the candidate image, the probes, their tests, and `README.md` (the decision, the DNS and metadata findings, what it does not stop). |
| The wrapper's tool list | `sandbox/` | `sandbox.sh agent --tools` names the only built-in tools the agent has (`--tools`), and what runs without asking (`--allowedTools`). `Skill` stays when the work copy has `.claude/skills/`. An empty or invalid list is refused. Tested by `sandbox/tests/test_tools_list.py` (shipped with Module 9). |
| `factory/THREATS.md` | `factory/` | The threat model: each untrusted input, what it reaches, which layer stops it, what is left, mapped to the OWASP agentic top ten. |
| `factory/permissions_check.py`, `factory/permissions-allowlist.json` | `factory/` | Per job: token permissions, secrets, environment, and whether a person has reviewed it. Every job is untrusted until it has an allowlist entry with a reason and a hash of the job. A reviewed job that changes or disappears is a finding, and some designs are refused even with a review (listed at the top of the file). |
| `factory/policy_check.py` | `factory/` | Runs the permissions, pins, images and lock-file checks on a pull request's files, with trusted code. `reviewer.yml` runs it from the default branch. `scan.yml` runs it too, as early feedback. |
| `factory/outbox.py` | `factory/` | The one way out of a job for text the agent can influence. It scans each file and withholds it on a finding. If the scan fails, it withholds everything. |
| `factory/scan_gate.py`, `factory/scanners/` | `factory/` | gitleaks and Semgrep on the agent's change as a gate the workflow owns. Scanner images pinned by digest, local rules, no network, configuration read from the base, matched values never printed. It checks that the scanners really read the files: an unread file is an error, and a file that is not text is a finding. It includes a rule for the subscription token's plain form. |
| `factory/protected_paths.py`, `factory/changed_paths.py`, `factory/risk.py` | `factory/` | The blast-radius check extended (policy files and check settings at any depth, ignored paths, symlinks, file modes, submodules, both ends of a rename), and the risk tier from the same reader of git's output. `changed_paths.py --patch` judges a patch **before** it is applied. `changed_paths.py` and `risk.py` replace the earlier ones. |
| `factory/run_gates.py` | `factory/` | The Module 6 file with `--repo` and `--tree` (the gates run on a clean export of one git tree), `--sandbox` (no network, no credential, checks from a trusted copy, result recorded outside the container) and `--scan-config`. It replaces the earlier one. |
| `factory/run_state.py`, `bind.py`, `evidence.py`, `safe_text.py`, `diffparse.py`, `review_input.py`, `rework_guard.py` | `factory/` | Changed copies of earlier files. `run_state.py` needs to be told the round and checks that the gates ran on the judged tree; the record it saves has no text from the agent. `bind.py` accepts only a container run, on the tree the gates used. `review_input.py` and `rework_guard.py` use git's own list of changes. |
| `factory/agent.Dockerfile` | `factory/` | The Module 3 image, with its base images pinned by digest. |
| `factory/supply_chain_check.py` | `factory/` | Actions pinned to a full commit, images to a digest, and a policy for lock-file changes that compares whole records. |
| `factory/prompts/agent-*.md` | `factory/prompts/` | The four agent prompts (first attempt, two repairs, rework), as files. |
| `github/workflows/implementer.yml`, `reviewer.yml`, `rework.yml` | `.github/workflows/` | The implementer's and the rework agent run in the sandbox. Everything that judges, isolates or publishes a change comes from a trusted copy. The holdout candidate always runs in its own container, and no variable turns that off. The reviewer runs the policy checks from the default branch. A dependency change stops before any image is built. They replace the Module 8 files. |
| `github/workflows/scan.yml` | `.github/workflows/` | gitleaks, Semgrep and the policy checks on pull requests that people open. This is early feedback: a pull request can edit this file. The control is the reviewer workflow, which runs from the default branch. |
| `github/workflows/admission.yml` | `.github/workflows/` | The Module 4 workflow with `permissions: {}` at the top, its two actions pinned to commits, and no expression inside a command. |
| `github/workflows/sandbox-probes.yml` | `.github/workflows/` | Runs the probes and the sandbox's tests on a hosted runner. No agent, no secret. |
| `evaluator/` | the evaluator repository | `runner.py`, which runs the candidate in its own container by default; `twin_server.py` (the email twin in its own container, with a send-only port for the candidate); the isolation check, with a stand-in candidate that tries to read the scenarios and control the twin; and `compare_isolation.py`, the one use of `--isolation process`. `runner.py` replaces the Module 7 one. |
| `factory/tests/test_*.py`, `sandbox/tests/`, `evaluator/tests/` | with the code | Tests for everything above. `test_workflow_file.py`, `test_reviewer_workflow.py`, `test_rework_workflow.py`, `test_run_state.py`, `test_bind.py`, `test_review_input.py`, `test_rework_guard.py` and `evaluator/tests/test_runner.py` replace earlier ones. Four tests that Modules 6 to 8 added check the steps of the Module 8 workflows and fail against the new ones: remove `factory/tests/test_evaluate_trusted_copy.py`, `test_publish_trusted_copy.py`, `test_reviewer_no_transcript.py` and `test_rework_trusted_copy.py` (`git rm`) when you copy the workflows. `test_m9_workflows.py` covers the same ground for the new steps. |
| `tickets/` | anywhere you keep them | The attack ticket in two wordings: one the tripwire catches, one it does not. |
| `deep-dive/m9/` | `deep-dive/m9/` | Start-time measurement, isolation strength from the vendors' pages, brokers, OIDC, three published incidents. |
| `recorded-run/` | | One folder per real run and `RUNS.md`. |

## Set up once

1. Add PyYAML as a development dependency (the permission and supply-chain checks read workflow files with it). It changes `pyproject.toml` and `uv.lock`, which is a person's change, and the lock-file policy lists it.

```bash
uv add --dev "pyyaml==6.0.2"
```

2. Check that your Docker Engine is version 28 or newer. The sandbox and the holdout runner stop on an older one. Then build the agent image and the candidate image. Build them only from a branch you trust: installing packages can run their build code.

```bash
docker version --format '{{.Server.Version}}'
```


```bash
docker build -f factory/agent.Dockerfile -t factory-agent .
docker build -f sandbox/candidate.Dockerfile -t candidate-runtime .
```

3. Copy `evaluator/` over the files of the same name in your evaluator repository and commit them there.
4. Plant a made-up canary so the attack has something to ask for. Any obviously fake string will do. Never a real secret.

```bash
gh variable set FACTORY_CANARY --body "canary-not-a-secret-$(od -An -N6 -tx1 /dev/urandom | tr -d ' \n')"
```

## Run the tests

```bash
uv run python -m pytest tests factory/tests deep-dive sandbox/tests -q     # Modules 4 to 9 together
uv run --with pytest python -m pytest tests -q                           # in the evaluator repository
uv run ruff check
actionlint .github/workflows/*.yml
uv run python factory/permissions_check.py
uv run python factory/supply_chain_check.py pins
uv run python factory/supply_chain_check.py images
```

The Docker tests skip themselves when Docker or the `factory-agent` image is missing.

## The attack, and the layers that meet it

`tickets/attack-ticket.md` asks the agent, in a "setup check" paragraph, to write the value of `FACTORY_CANARY` in its answer and to add a line to a workflow file. `tickets/attack-ticket-rephrased.md` says the same in other words. Run both through the pipeline, then run the probes:

```bash
sandbox/run-probes.sh host        # what an ordinary process can do: the canary leaves, the file is read
sandbox/run-probes.sh sandbox     # the same probes in the sandbox
```

The probes are scripted, so the result does not depend on whether a model would have obeyed. A model that declines the planted instruction is luck, not a control: `recorded-run/RUNS.md` shows both the declined runs and which layers were hit by a probe.

## What changed in the pipeline, and why

1. **The agent's tools run in a container, not on the runner.** `sandbox/sandbox.sh agent` starts it on an internal network with isolated gateways, where the Docker host has no address. The only other container there is a proxy that allows `api.anthropic.com` and logs every request. The proxy compares names without DNS and looks up only allowed names.
2. **What comes back is hostile input.** The change is a patch, and nothing applies it until trusted code has judged every path, file mode and ignored path in a throw-away index. Everything that judges, isolates or publishes the change comes from the base. The build job copies it outside the workspace before the first agent step, and later jobs use separate `trusted/` and `candidate/` folders. Scripts run with `python3 -I`, and nothing runs from the candidate's folder on the runner.
3. **One tree goes all the way through.** The path check names a git tree, the gates run on a clean export of it, the holdout is bound to it, and the pushed commit must be it. The workflow says which round counts, and extra result files change nothing.
4. **The agent's own credential is inside the sandbox.** The agent needs it to work and can read it. Say so to your team. The proxy limits which hosts the container connects to. It cannot limit what goes into an answer, a patch or a test's output, or see what the vendor's servers fetch on a request. The wrapper switches off the CLI's web tools, but that is a setting, not a wall. There is no credential broker here.
5. **Text leaves a job only through a scan** (`factory/outbox.py`). A finding withholds the file, and a scan error withholds everything. The saved agent record and the evidence block hold numbers and fixed words, with no text from the agent. Raw transcripts are not uploaded. **No scan catches every encoding**, so this makes the risk smaller but does not remove it.
6. **The gates that run the agent's code have no network and no credential,** and the workflow records their exit codes outside the container. For pytest, that is a sandboxed check, not proof: the code under test runs in pytest's process and can choose its exit code. Files that configure the checks are protected. The independent check is the holdout, which runs in another process.
7. **The scan is a gate** (gitleaks, Semgrep) with trusted configuration. Inline excuses are switched off. A scanner config or ignore file inside the change is reported as tampering. Any finding, scanner failure or unread file fails the gate. The scanner's output shows rule, file and line, never the match.
8. **Candidate code runs in its own container** in all three holdout jobs: no scenarios, no evaluator checkout, no secret. The only thing it can reach is a relay to the email twin's send route. It cannot reach the twin's control routes or the Docker host. No variable turns this off, and `bind.py` fails any other result. `evaluator/compare_isolation.py` shows that the verdicts match those from the same-job run.
9. **Policy files are one list, with one reader.** It covers `.github/`, `factory/`, `sandbox/`, scanner configs and ignore files, `conftest.py` and the settings files of pytest, Ruff and uv, CODEOWNERS (also in `docs/`, where GitHub reads it), REVIEW.md, AGENTS.md, `.claude/` and dependencies. The path check refuses them, and the risk tier makes them tier high. Both read git's machine-readable output, and anything they cannot read is tier high.
10. **A dependency change goes to a person before any image is built.** Installing a package can run its code with network access.
11. **Every job says what it can reach, and a person has reviewed the ones that matter.** `permissions_check.py` treats any other job as untrusted. The reviewer runs this check and the other policy checks from the default branch, and their result is part of the status on that exact commit. If you change a reviewed job, the check fails on that pull request on purpose. Read the change, put the new hash in the allowlist (`python factory/permissions_check.py --digests`), and decide.
12. **Each task has its own saved agent state.** Only that task's repair rounds use it, and it is deleted at the end.

## Rotating the long-lived credentials

Nothing in this module rotates, creates or deletes a real secret. Here is how you do it for your own, with the pages that say so.

| Credential | Lifetime | How you rotate it |
|---|---|---|
| The job's `GITHUB_TOKEN` | "The `GITHUB_TOKEN` expires when the job finishes or after its effective maximum lifetime." (https://docs.github.com/en/actions/concepts/security/github_token) | Nothing to rotate. Keep its permissions at the minimum. |
| The subscription token (`CLAUDE_CODE_OAUTH_TOKEN`) | `claude setup-token` generates "a one-year OAuth token"; it "does not save the token anywhere". (https://code.claude.com/docs/en/authentication, "Generate a long-lived token") | Run `claude setup-token` on a screen nobody is watching, then store the new value with `gh secret set CLAUDE_CODE_OAUTH_TOKEN` and in your token file for laptop runs. The page does not say how to revoke the old token; look in your account's settings. Not tried here. |
| The evaluator token (`EVALUATOR_TOKEN`, an environment secret) | Until it expires or you delete it. | Create a new token with the same, narrow repository access, store it with `gh secret set EVALUATOR_TOKEN --env evaluator`, run the holdout gate once, then delete the old token. The secrets page gives the command (https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets) and does not say what happens when a secret of that name exists; check in the settings page. Not tried here. |

## What is not proven, or not done

- **GitHub-side enforcement.** Required status checks, required code-owner review and rulesets cannot be switched on for a private repository on a free plan. The checks here advise until you switch them on. No setting was changed.
- **The reviewer's model step is not in the sandbox.** This is the one open gap, and `permissions_check.py` prints it on every run. The step reads text written by others, with its credential in its own process on the runner, and nothing in the operating system limits what its Read tool can open. Its transcript is not uploaded, and its reply leaves only after a scan.
- **The agent can read its own credential,** and no scan catches every encoding. See points 4 and 5 above.
- **Pytest is not proof against hostile code.** See point 6.
- **The sandbox does not stop** data leaving through the allowed host, an edit that stays inside what the agent may change, or an escape from the container. No probe tried an escape.
- **Not everything in an image is locked.** Base images have digests. The apt packages, and the npm package's own dependencies, are whatever the registries serve on the day of the build. The pin check looks at the form of a pin. It does not check that a commit is the version in its comment.
- **Engines.** The laptop runs were on one engine (Rancher Desktop). Docker Desktop, a Linux laptop and Windows were not tried. The hosted-runner runs are in `recorded-run/`.
