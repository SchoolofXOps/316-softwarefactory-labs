# Module 13: Autonomy levels, governance and brownfield adoption (lab assets)

Copy the pieces into your own repository. Paths below are inside this folder; the right-hand column is where each goes. Module 13 is an overlay on Module 12: only files that are new or changed are here. Everything here was run against a real repository. `recorded-run/` holds what those runs produced, and `recorded-run/RUNS.md` is the one table of them. No model runs in this module, and no kind cluster is needed.

| Here | Goes to | What it is |
|---|---|---|
| `factory/autonomy.yaml` | `factory/` | **What the factory may do on its own**, by task class and risk tier, on the ladder observe, propose, patch, repair, merge. Every grant has a reason, the login of the code owner who approved it, and when. The starting grants name `OWNER`; your first promotion writes your login. Nothing starts at `merge`. |
| `factory/autonomy.py` | `factory/` | **The strict loader.** A class, tier, level or key it does not know, a grant without a reason, approver or date, or a file outside its small YAML subset, counts as `observe`. It also holds the rules the file cannot change (below), the demotion record format, and `promote` and `grant`. |
| `factory/dep_update.py` | `factory/` | **Recognises a dependency update from the change itself**, never from a label, and makes one (`make`, the script that produced the lab's two updates). |
| `factory/autonomy_events.py` | `factory/` | The live side: provenance and demotion records (`collect`), the revert and incident rule (`demote`, `incident`), and the sampling audit (`record-merge`, `sample`). |
| `factory/agent.Dockerfile` | `factory/` | The gate image, now built with `uv sync --frozen --no-build`: a package with no wheel stops the build instead of running its build code. Replaces the earlier one. |
| `factory/merge_policy.py`, `factory/merge-policy.json` | `factory/` | The Module 8 policy now reads `autonomy.yaml`: the fourth outcome, `merge_without_human_review`, is switched on for `dependency-update` only, and only when the class is at `merge` for the change's tier. Everything else keeps the Module 8 and 12 rules. Replace the earlier ones. |
| `github/workflows/dependency-update.yml` | `.github/workflows/` | **Opens, checks and, if the policy says so, merges one dependency update.** No model, no secret. |
| `github/workflows/autonomy.yml` | `.github/workflows/` | **Demotes on a revert** after every push to `main`, or on an incident ticket; **proposes a promotion** as a pull request for a code owner. No model, no secret. |
| `factory/permissions-allowlist.json`, `github/CODEOWNERS` | `factory/`, `.github/` | The reviewed entries for the four new jobs that write, and a code-owner line for `factory/autonomy.yaml`. Replace `@OWNER` with your login. Replace the earlier ones. |
| `factory/tests/test_*.py` | `factory/tests/` | Tests for everything above. `test_merge_policy.py` and `test_m12_maintenance.py` replace the earlier ones: the class now comes from trusted code, not from a `class:` label. |
| `deep-dive/m13/` | `deep-dive/m13/` | The demotion floor, the sampling arithmetic, and the cost of an error against the cost of checking, from the recorded runs. |
| `lab-env.sh` | not copied: `source` it from the labs folder | **The lab's shell helpers**: the repository and login variables, `finish`, `newest_run`, `run_dep`, `pr_of`, `policy_of`, `level_now`, and the check that the earlier modules' files are in place. It reads no credential. |
| `pilot-charter.md` | your notes | **A one-page charter** for a pilot on a repository from your own work: who owns specs, gates, the harness and the autonomy switch, and the adoption order. Not part of CourseFlow. |
| `recorded-run/` | | One folder per real run, `RUNS.md`, and `runs.json` (what the cost model reads). |

## Run the tests

```bash
uv sync
uv run python -m pytest tests factory/tests deep-dive sandbox/tests gateway/tests -q
uv run ruff check
actionlint .github/workflows/*.yml
uv run python factory/permissions_check.py
uv run python factory/supply_chain_check.py pins
uv run python -I factory/autonomy.py check
uv run python -I factory/autonomy.py show
```

## What the file cannot change

`autonomy.yaml` is a policy file under `factory/`, so a change to it is high tier and needs a code owner. On top of that, the code enforces five rules, whatever the file says:

1. **Only a class the factory recognises from the change can reach `merge`.** Today that is `dependency-update`. A `docs` grant at `merge` counts as `repair`: a docs change is only known from its paths, and a label can be added by anyone who can triage.
2. **`merge` needs provenance.** Every commit that changed `autonomy.yaml`, back to the oldest one that holds a `merge` grant, must have come through a pull request that a code owner approved at its final commit, and the file on `main` must be exactly the file in that approved head (a grant pushed earlier cannot ride along with a later approved change). The code owners are read from `CODEOWNERS` as it was before the change, the pull request must not touch `CODEOWNERS`, and an approval counts only from an account with write, maintain or admin access. The grant's `approved_by` must name one of those approvers. A direct push, or a pull request the factory merged itself, leaves `merge` counting as `repair`.
3. **Instruction files, factory policy and protected paths never merge without a person,** and neither does a high-tier change. The one exception is `uv.lock` at the root, for a change `dep_update.py` has recognised line by line.
4. **A demotion only lowers.** It is a record outside the file (below), and only a new grant, with a new `approved_at`, in a new reviewed pull request, clears it (`action=grant` below writes one).
5. **Anything unknown is `observe`.**

## What counts as a dependency update

| Rule | Why |
|---|---|
| Exactly one file changes: `uv.lock` at the root, edited in place | `pyproject.toml` also holds the settings of pytest, Ruff and mypy, so a change there is a person's |
| The lock file's header and its set of packages are the same | No package is added or removed |
| Exactly one package changes, not the project itself | One change, one revert |
| From the default index, before and after; same dependencies | A new source or a new dependency is a new decision |
| A newer plain release (`1.2.3`): no pre-release, dev, post, local or epoch part | A pre-release is not a dependency update |
| Every file from the index's download host, with a sha256, and named exactly for the new version (the file name is parsed, so `1.2.9` is not `1.2`) | A file for another version is not this update |
| At least one wheel that installs in the gate image with no build: pure Python, or Linux x86_64 for Python 3.12 | A source archive runs build code when it is installed. The gate image is built with `--no-build`, so a missing wheel stops the build |
| **Before anything installs or builds it:** the index says the release is at least `FACTORY_DEP_MIN_AGE` old and no file of it is yanked; any error asking the index counts as no | A hijacked release is usually yanked within days. The audit and the revert act after the merge; this is what stands before it |
| Opened by the Actions bot from this repository on `deps/NAME-VERSION`, into `main`, not a draft | The known source is the factory's own workflow |
| Tier low inside one major version (`0.54` to `0.55` is low), medium across one | A `risk:` label can only raise it. A 0.x minor release counts as low in this lab on purpose: the lab's bad update is `0.54` to `0.55`. To make a 0.x minor release medium, set `ZERO_MINOR_IS_MEDIUM = True` in `factory/dep_update.py` (a change to a policy file, so a code owner reviews it). A jump of several minors inside one major is low too |

## The dependency-update workflow

```bash
gh workflow run dependency-update.yml -f package=opentelemetry-api -f version=1.45.3
gh workflow run dependency-update.yml -f pr=N        # check an open update again
```

| Job | Token | What it does |
|---|---|---|
| `make` | read | Asks the index about the release (age, yanked), then runs `uv lock --upgrade-package NAME==VERSION` on a copy of `main` and recognises the result |
| `open` | write | Recognises the commit again, pushes `deps/NAME-VERSION`, opens the pull request (labels `class:dependency-update`, `factory:no-chain`). Runs no package code |
| `check` | read | Recognises the change from git, asks the index about the release again, runs the policy checks, builds the gate image with the **new** lock file (only if the release was cleared) and runs every standing gate in the container with no network. Records the release result and the tip of `main` it saw |
| `decide` | write | Runs only `main`'s code. Reads provenance and every demotion record, runs the merge policy, and only on `merge_without_human_review` merges the checked commit (`--match-head-commit`). Merges only if `main` has not moved since the check (otherwise run `-f pr=N` again). Then records the merge and samples it |

The hidden scenarios do not run for a dependency update: Module 8 runs them when `app/` or `migrations/` change, and a lock-file bump changes neither path. The sampling audit and the revert rule are there for what the gates cannot see.

Use the package name as it appears in `uv.lock` (lower case). A merge made with the workflow's own token starts no other workflow, so an autonomous merge does not start the delivery workflow either; the next change a person merges carries it.

## The sampling audit

After each autonomous merge, `decide` counts the class's autonomous merges (the pull requests labelled `autonomy:merged` and `class:dependency-update`, plus the one just merged). Merge number k is read by a person when k is a multiple of N: an `autonomy:audit` ticket with what to check. The same history always picks the same merge.

## Demotion

When a person pushes a revert of an autonomous merge to `main` (the commit says `This reverts commit SHA.`, as `git revert` and GitHub's Revert button write it), `autonomy.yml` checks that SHA was merged by the factory on its own and that the revert came inside the window. If so, it posts one commit status, context `factory/autonomy-demotion`, on the commit that holds the grant:

```
demote dependency-update low merge->repair grant=2026-12-03T09:22Z pr=#117
```

GitHub keeps every status and has no way to delete one, and the loader reads all of them, not the latest. So the factory can lower a level and can never raise one. An incident does the same: a ticket labelled `incident` with a line `Caused-by: #PR`, then `gh workflow run autonomy.yml -f action=incident -f issue=N`.

## Promotion

```bash
gh workflow run autonomy.yml -f action=promote -f class=dependency-update -f tier=low \
  -f level=merge -f reason="Lock-only bumps of one package we already use; every gate runs with the new version"
```

The workflow writes the grant (your reason, your login as `approved_by`, the time) and opens a pull request. It never approves or merges it. You approve it as a code owner and merge it. Because the Actions bot opened it, you can approve it: GitHub does not let anyone approve their own pull request.

`promote` only writes a level higher than the one in the file. Two things need a different action.

## Lowering a grant, and restoring one after a demotion

On a repository with one maintainer you can never approve a change you wrote yourself, so editing `factory/autonomy.yaml` in your own pull request leaves a grant that does not count. The way through is the same as for a promotion: let the Actions bot write the change, then approve and merge it. `action=grant` writes any valid level for one class and tier, and takes the same inputs as `promote`.

Lower a grant on purpose (here from `merge` to `patch`):

```bash
gh workflow run autonomy.yml -f action=grant -f class=dependency-update -f tier=low \
  -f level=patch -f reason="Pausing autonomous merges while we review the last month of updates"
```

Restore a grant after a demotion. A demotion lowers the effective level (the file still says `merge`, `autonomy.py level --live` says `repair`). The record names the grant by its `approved_at`, so a grant written again at the same level, with a new date, is a new grant and the record no longer applies:

```bash
gh workflow run autonomy.yml -f action=grant -f class=dependency-update -f tier=low \
  -f level=merge -f reason="Reviewed the reverted update and the gates that missed it; restoring the grant"
```

Both open a pull request. Approve it and merge it as a code owner; the new grant counts only after that, at the pull request's final commit. The same rules as everywhere else hold: a class that cannot be recognised from the change itself is refused `merge`, the reason is one line of 20 to 200 characters of letters, digits, spaces and basic punctuation, and a grant written at the date the file already has is refused (start it again a minute later). Nothing here removes a demotion record, and nothing can: the record only stops applying to a newer grant.

## Every time-bound value is a parameter

The default is the value for real use. The lab sets the short value.

| What | Where | Real value | Lab value |
|---|---|---|---|
| Sampling audit: one autonomous merge in N | repository variable `FACTORY_AUDIT_EVERY` | 5 | 2 |
| Demotion window | repository variable `FACTORY_DEMOTION_WINDOW` | `7d` | `15m` |
| Youngest release that may merge | repository variable `FACTORY_DEP_MIN_AGE` | `7d` | `0d` |

A value that cannot be read falls back to the safe side: an audit value outside 1 to 100 reads every merge, a window that cannot be read is 7 days, and a release age that cannot be read is 7 days (the age takes `h` and `d`, for example `12h`, `7d`, `0d`). Set the lab values with `gh variable set FACTORY_AUDIT_EVERY --body 2` and `gh variable set FACTORY_DEP_MIN_AGE --body 0d`, and delete all three in Teardown. The lab needs `0d` because the two prepared releases are only days old; with the real value the workflow refuses them until they are seven days old, which is the control working.

## The two prepared updates

| Update | Tier | What happens in the recorded run |
|---|---|---|
| `opentelemetry-api` 1.45.2 to 1.45.3 | low | Opened before the promotion: every gate passed and the policy said a person merges. Checked again after the promotion: merged without human review |
| `uvicorn` 0.54.0 to 0.55.0 | low (a minor release inside major 0) | Every gate passed; merged without human review; sampled for audit. Reverted, which demoted the class. The same update opened again was left for a person |

Why the second one is the bad one: its release notes list behaviour changes, and one of them is visible in production and invisible to the gates. CourseFlow's tests call the app in-process, never through uvicorn, and the access log of the running server changes for an encoded path (`recorded-run/07-access-log/`): `/api/workshops%2F1` used to be logged as `/api/workshops/1`. A log query or alert keyed on the decoded path stops matching. In the recorded run the revert is a person's decision; the demotion that follows needs nobody.

## What is not proven, or not done

- **The incident path** (`-f action=incident`) is tested, not run live.
- **A revert outside the window** is tested, not run live.
- **The hidden scenarios do not run for a dependency update** (see above).
- **An autonomous merge starts no delivery**; the revert, merged by a person, did.
- **The release age and yank check, the `--no-build` image and the provenance checks are proven by tests against recorded index and GitHub answers**, not by a live run of this version.

## Limits that remain

- Anyone who can write commit statuses can post a demotion record. That can only lower a level. A record that cannot be read and names no class is reported and ignored; one that names a class lowers that class only.
- Anyone who can triage can remove `autonomy:merged`, which takes a merge out of the sampling count and out of the revert rule. Removing it is visible in the pull request's history. The sampling position is also predictable, and a label that is gone before a revert stops the demotion; a person who must not be able to do this restricts who may triage.
- A demotion needs `This reverts commit SHA.` in a pushed commit. GitHub's Revert button writes it when the squash default keeps the commit message; if your repository's squash default is "Pull request title", or the person reverts by hand, or downgrades the package in a new pull request, no demotion is written. Use an incident ticket (`-f action=incident`) for those.
- The age floor and the yank check cover a release that is known to be bad within days. A malicious release that stays on the index longer, or code that waits for the network and passes the gates (which run with no network), is caught only by the sampling audit and the revert, after the merge. Those never act before the code has run once on the machines that install the new lock file, including your own laptop at the next `uv sync`.
- The gates run on the pull request's own tree, not on the tree that would result from merging into a `main` that moved since the branch was made. The workflow refuses to merge if `main` moved after the check, not before it.
- A change older than the oldest `merge` grant is not checked for provenance; neither is a history of 100 commits or more of `autonomy.yaml` (provenance then fails, on purpose).
- The sampling schedule is predictable. It measures the bad rate; the revert rule is the control.
- `approved_by` is written when the promotion is proposed. What is checked is that an approver (a code owner with write access, counted from `CODEOWNERS` as it was before the change) approved the pull request at its final commit, and that `approved_by` is one of the approvers of the changes checked.
