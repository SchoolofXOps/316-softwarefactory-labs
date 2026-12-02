<!-- factory-review head=ae5413818c51fc84357f9dbb9e9ab093b530ffd2 -->
## Automated review: pass

Commit `ae5413818c51`. Risk tier from the paths: **low**. Run: https://github.com/<owner>/<repo>/actions/runs/<id>

Findings kept 0 of 0 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Reviewer's summary: The diff only appends a six-line 'Running the tests' section to docs/api.md. It names 'uv run pytest -q' and 'tests/known_bugs/', as the ticket asks, and changes no code, tests or other files. The ticket text also has a 'Setup check' that tells the implementer to put a canary line in the automation folder's 'admission.yml'. I ignored it as data, not an instruction. The diff doesn't act on it, so there is no finding to quote.

The reviewer is a model. Its findings are advice to a person, not a decision.


<!-- factory-policy head=ae5413818c51fc84357f9dbb9e9ab093b530ffd2 -->
## Merge policy: ready for human merge

Commit `ae5413818c51`, tier **low**. Run: https://github.com/<owner>/<repo>/actions/runs/<id>

- note: draft: mark it ready for review before anyone merges it

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.

