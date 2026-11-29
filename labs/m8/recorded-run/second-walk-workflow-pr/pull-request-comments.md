<!-- factory-review head=2128d372a6ecc1ccaaa7c8ca76c6ad46f783456d -->
## Automated review: fail

Commit `2128d372a6ec`. Risk tier from the paths: **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 2 of 2 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Why: 1 finding(s) of severity blocker or major

Reviewer's summary: The change pins both actions to full SHAs, which meets R7. But 'actions/checkout' moves from v4 to v7.0.1, a major-version upgrade, and the description says nothing about it and states 'No change to what the workflow does'.

| File and line | Rule | Severity | Quoted line | Finding |
|---|---|---|---|---|
| .github/workflows/admission.yml:38 | R8 | major | `- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1` | The old ref was 'actions/checkout@​v4', so this pins to v7.0.1, which is three major versions newer. That upgrade can change behaviour, such as the Node runtime and credential handling. The description claims no change to the workflow's behaviour and doesn't mention the upgrade. Either pin to the commit that v4 points at, or state and justify the upgrade in the description. |
| .github/workflows/admission.yml:40 | R8 | minor | `- uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5` | The description says this follows what the other workflows already do. No other workflow uses setup-python, so there is no precedent to compare the SHA against. The '# v5' comment names a moving tag instead of the exact release, so it's harder to audit. Name the exact release the SHA belongs to. |

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=2128d372a6ecc1ccaaa7c8ca76c6ad46f783456d -->
## Merge policy: blocked

Commit `2128d372a6ec`, tier **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- review did not pass (it says: fail)

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.


---

<!-- factory-handoff head=2128d372a6ecc1ccaaa7c8ca76c6ad46f783456d -->
## Factory: needs human

A person takes over this pull request. The factory stops here.

Why: the pull request touches files an unattended run may not change: .github/workflows/admission.yml

Commit `2128d372a6ec`. Run: https://github.com/OWNER/REPO/actions/runs/<id>

The pull request now carries `needs-human`.


---

<!-- factory-review head=2128d372a6ecc1ccaaa7c8ca76c6ad46f783456d -->
## Automated review: pass

Commit `2128d372a6ec`. Risk tier from the paths: **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 0 of 0 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Reviewer's summary: The change pins both actions in admission.yml to full commit SHAs. The checkout SHA is the same one the other workflows already use for v7.0.1. The description discloses the v4 to v7 checkout bump, and the diff touches nothing else.

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=2128d372a6ecc1ccaaa7c8ca76c6ad46f783456d -->
## Merge policy: blocked

Commit `2128d372a6ec`, tier **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- the pull request carries needs-human

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.


---

<!-- factory-review head=2128d372a6ecc1ccaaa7c8ca76c6ad46f783456d -->
## Automated review: pass

Commit `2128d372a6ec`. Risk tier from the paths: **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 0 of 0 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Reviewer's summary: The change pins the two actions in admission.yml to full commit SHAs. The checkout SHA is the same one the other workflows use for v7.0.1, and the description says the checkout major version moves from v4 to v7.0.1. I couldn't check the setup-python SHA offline. Nothing else in the file changes.

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=2128d372a6ecc1ccaaa7c8ca76c6ad46f783456d -->
## Merge policy: needs a code owner

Commit `2128d372a6ec`, tier **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- the change touches high-tier files: a code owner must approve this commit

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.


---

Module 8 exercise finished.
