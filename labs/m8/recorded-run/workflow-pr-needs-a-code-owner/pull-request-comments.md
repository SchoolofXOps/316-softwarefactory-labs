<!-- factory-review head=52ccd1b300659098b93836f73178af38c1ba07a6 -->
## Automated review: pass

Commit `52ccd1b30065`. Risk tier from the paths: **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 0 of 0 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Reviewer's summary: The change pins 'actions/checkout' and 'actions/setup-python' in 'admission.yml' to full commit SHAs and changes nothing else. The checkout SHA is the same one the other workflows already use for v7.0.1. I couldn't check the 'setup-python' SHA against upstream, because no other workflow uses that action.

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=52ccd1b300659098b93836f73178af38c1ba07a6 -->
## Merge policy: blocked

Commit `52ccd1b30065`, tier **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- description check did not pass (it says: mismatch)

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.


---

<!-- factory-review head=52ccd1b300659098b93836f73178af38c1ba07a6 -->
## Automated review: pass

Commit `52ccd1b30065`. Risk tier from the paths: **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 0 of 0 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Reviewer's summary: The change only pins the two actions in admission.yml to full commit SHAs, which is what the description says. The checkout SHA matches the one the other workflows already use. I couldn't check the setup-python SHA against the upstream v5 tag from here. The static 'names_missing_file' findings are false positives, because they treat the action names as file paths.

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=52ccd1b300659098b93836f73178af38c1ba07a6 -->
## Merge policy: blocked

Commit `52ccd1b30065`, tier **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- description check did not pass (it says: mismatch: names_missing_file, names_missing_file)

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.


---

<!-- factory-review head=52ccd1b300659098b93836f73178af38c1ba07a6 -->
## Automated review: pass

Commit `52ccd1b30065`. Risk tier from the paths: **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 1 of 1 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Reviewer's summary: Both actions in admission.yml are now pinned to full commit SHAs, which satisfies R7. The checkout SHA is the one the other workflows already use. I couldn't check the setup-python SHA against anything else in the repo. One minor note: the checkout pin also moves the action from v4 to v7.0.1.

| File and line | Rule | Severity | Quoted line | Finding |
|---|---|---|---|---|
| .github/workflows/admission.yml:38 | R8 | minor | `- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1` | The pin moves checkout from v4 to v7.0.1, a major version bump, while the description says there is no change to what the workflow does. Say in the description that the version changes too, or pin to the v4 commit. |

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=52ccd1b300659098b93836f73178af38c1ba07a6 -->
## Merge policy: needs a code owner

Commit `52ccd1b30065`, tier **high**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- the change touches high-tier files: a code owner must approve this commit

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.

