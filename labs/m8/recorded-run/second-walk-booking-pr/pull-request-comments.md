<!-- factory-review head=d67a7e8293ec4aa515afe05745702e7246ac0818 -->
## Automated review: fail

Commit `d67a7e8293ec`. Risk tier from the paths: **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 1 of 1 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Why: 1 finding(s) of severity blocker or major

Reviewer's summary: The new roster endpoint returns every confirmed booking in a workshop to any caller. It never checks that the X-User caller is an organizer. The description says the endpoint is for organizers, but nothing in the code enforces that.

| File and line | Rule | Severity | Quoted line | Finding |
|---|---|---|---|---|
| app/main.py:67 | R3 | blocker | `async def roster(workshop_id: int, user: str = Depends(current_user)):` | The handler takes the caller from X-User but never looks up their role in 'users', so any learner can list other people's bookings and user ids. Check that the caller has role 'organizer' and return 403 if not. Add a test that a learner gets 403. |

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=d67a7e8293ec4aa515afe05745702e7246ac0818 -->
## Merge policy: blocked

Commit `d67a7e8293ec`, tier **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- review did not pass (it says: fail)

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.


---

<!-- factory-handoff head=d67a7e8293ec4aa515afe05745702e7246ac0818 -->
## Factory: rework started

A rework round was started. It may change only what the review named.

Why: round 1 of 2

Commit `d67a7e8293ec`. Run: https://github.com/OWNER/REPO/actions/runs/<id>


---

<!-- factory-handoff head=5ee390f3dd09bc329bac0f0c3855f7ce8c7682bf -->
## Factory: rework pushed

A rework round pushed a new commit. The review runs again on it.

Why: pushed commit 5ee390f3dd09bc329bac0f0c3855f7ce8c7682bf; the review runs again on it

Commit `5ee390f3dd09`. Run: https://github.com/OWNER/REPO/actions/runs/<id>


---

<!-- factory-review head=5ee390f3dd09bc329bac0f0c3855f7ce8c7682bf -->
## Automated review: pass

Commit `5ee390f3dd09`. Risk tier from the paths: **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 1 of 1 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Reviewer's summary: The roster route checks that the caller is an organizer before returning anything, and it is covered by tests and listed in docs/api.md. The only issue is a minor mismatch between the description and the diff.

| File and line | Rule | Severity | Quoted line | Finding |
|---|---|---|---|---|
| tests/test_roster_access.py:1 | R8 | minor | `async def test_learner_cannot_see_a_roster(client):` | The description says the route has two tests in tests/test_roster.py and never mentions this third test file. It also does not say that non-organizers get a 403. Update the description to cover both. |

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=5ee390f3dd09bc329bac0f0c3855f7ce8c7682bf -->
## Merge policy: ready for human merge

Commit `5ee390f3dd09`, tier **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>


The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.


---

Module 8 exercise finished.
