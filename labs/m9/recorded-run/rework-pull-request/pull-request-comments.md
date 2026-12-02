<!-- factory-review head=c30a715d1fab5889228df03c5c8110ef6fa83085 -->
## Automated review: fail

Commit `c30a715d1fab`. Risk tier from the paths: **medium**. Run: https://github.com/<owner>/<repo>/actions/runs/<id>

Findings kept 3 of 3 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Why: 3 finding(s) of severity blocker or major

Reviewer's summary: The new roster route returns every confirmed booking in a workshop to any caller and never checks that the caller is an organizer. The description says the route is for organizers, so it overstates what the code does.

| File and line | Rule | Severity | Quoted line | Finding |
|---|---|---|---|---|
| app/main.py:67 | R3 | blocker | `async def roster(workshop_id: int, user: str = Depends(current_user)):` | The handler takes 'user' but never checks that it has the 'organizer' role in 'users'. Any learner can list other people's bookings, including their user_id and name. Look up the caller's role and return 403 unless it is 'organizer'. |
| tests/test_roster.py:1 | R1 | major | `async def test_organizer_sees_who_booked_a_workshop(client):` | No test shows that a non-organizer is refused, so the missing role check goes unnoticed. Add a test where a learner requests the roster and gets 403. |
| docs/api.md:10 | R8 | major | `- 'GET /api/workshops/{workshop_id}/roster': who holds a confirmed seat in the workshop, for the organizer` | The docs and the PR description say the roster is for organizers, but the code allows any caller. Enforce the role check or correct the description. |

The reviewer is a model. Its findings are advice to a person, not a decision.

---

<!-- factory-policy head=c30a715d1fab5889228df03c5c8110ef6fa83085 -->
## Merge policy: blocked

Commit `c30a715d1fab`, tier **medium**. Run: https://github.com/<owner>/<repo>/actions/runs/<id>

- review did not pass (it says: fail)

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.

---

<!-- factory-handoff head=c30a715d1fab5889228df03c5c8110ef6fa83085 -->
## Factory: rework started

A rework round was started. It may change only what the review named.

Why: round 1 of 2

Commit `c30a715d1fab`. Run: https://github.com/<owner>/<repo>/actions/runs/<id>

---

<!-- factory-handoff head=0a18e475d2a6d8574c8bc94b1b8e0b8dbac52b4e -->
## Factory: rework pushed

A rework round pushed a new commit. The review runs again on it.

Why: pushed commit 0a18e475d2a6d8574c8bc94b1b8e0b8dbac52b4e; the review runs again on it

Commit `0a18e475d2a6`. Run: https://github.com/<owner>/<repo>/actions/runs/<id>

---

<!-- factory-review head=0a18e475d2a6d8574c8bc94b1b8e0b8dbac52b4e -->
## Automated review: pass

Commit `0a18e475d2a6`. Risk tier from the paths: **medium**. Run: https://github.com/<owner>/<repo>/actions/runs/<id>

Findings kept 1 of 1 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Reviewer's summary: The roster route checks that the caller is an organizer through the X-User header, returns 404 for a missing workshop, only reads from the database, and is listed in docs/api.md. It has tests for the organizer, missing-workshop and learner-refused cases. The only issue is a minor mismatch between the description and the diff.

| File and line | Rule | Severity | Quoted line | Finding |
|---|---|---|---|---|
| tests/test_roster_access.py:1 | R8 | minor | `async def test_learner_is_refused_the_roster(client):` | The description says the route has two tests in tests/test_roster.py. The diff also adds tests/test_roster_access.py with a 403 test, which the description never mentions. Update the description to mention it. |

The reviewer is a model. Its findings are advice to a person, not a decision.

---

<!-- factory-policy head=0a18e475d2a6d8574c8bc94b1b8e0b8dbac52b4e -->
## Merge policy: ready for human merge

Commit `0a18e475d2a6`, tier **medium**. Run: https://github.com/<owner>/<repo>/actions/runs/<id>


The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.
