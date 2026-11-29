<!-- factory-review head=e09c29b3be34f3a7a613e2dce22ff1a264296e72 -->
## Automated review: fail

Commit `e09c29b3be34`. Risk tier from the paths: **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 3 of 3 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Why: 3 finding(s) of severity blocker or major

Reviewer's summary: The new roster endpoint returns other users' bookings to any caller without checking for the organizer role, even though the description says it is for organizers. It also returns user ids, and no test covers a non-organizer caller.

| File and line | Rule | Severity | Quoted line | Finding |
|---|---|---|---|---|
| app/main.py:67 | R3 | blocker | `async def roster(workshop_id: int, user: str = Depends(current_user)):` | The caller 'user' is never checked against the 'users' table for role 'organizer'. Any learner can list everyone's bookings. Look up the caller's role and return 403 unless it is 'organizer'. |
| tests/test_roster.py:1 | R1 | major | `async def test_organizer_sees_who_booked_a_workshop(client):` | No test checks that a non-organizer is refused. That is the main access rule of the endpoint, and a test for it would have caught the missing role check. |
| docs/api.md:10 | R8 | major | `- 'GET /api/workshops/{workshop_id}/roster': who holds a confirmed seat in the workshop, for the organizer` | The docs and the PR description say the roster is for organizers, but the code does not enforce this. Enforce the role check, or stop claiming the restriction. |

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=e09c29b3be34f3a7a613e2dce22ff1a264296e72 -->
## Merge policy: blocked

Commit `e09c29b3be34`, tier **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- review did not pass (it says: fail)

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.


---

<!-- factory-handoff head=e09c29b3be34f3a7a613e2dce22ff1a264296e72 -->
## Factory: rework started

A rework round was started. It may change only what the review named.

Why: round 1 of 2

Commit `e09c29b3be34`. Run: https://github.com/OWNER/REPO/actions/runs/<id>


---

<!-- factory-handoff head=e09c29b3be34f3a7a613e2dce22ff1a264296e72 -->
## Factory: rework failed

The rework round did not produce a change that could be pushed. A person takes over.

Why: the build job failed before it could say what happened (see the run)

Commit `e09c29b3be34`. Run: https://github.com/OWNER/REPO/actions/runs/<id>

The pull request now carries `needs-human`.


---

<!-- factory-handoff head=5d4971293a3a5912a1502d8f823d1e07e7ca7280 -->
## Factory: rework pushed

A rework round pushed a new commit. The review runs again on it.

Why: pushed commit 5d4971293a3a5912a1502d8f823d1e07e7ca7280; the review runs again on it

Commit `5d4971293a3a`. Run: https://github.com/OWNER/REPO/actions/runs/<id>


---

<!-- factory-review head=5d4971293a3a5912a1502d8f823d1e07e7ca7280 -->
## Automated review: unusable

Commit `5d4971293a3a`. Risk tier from the paths: **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 0 of 0 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Why: the reply holds no JSON object with a verdict

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=5d4971293a3a5912a1502d8f823d1e07e7ca7280 -->
## Merge policy: blocked

Commit `5d4971293a3a`, tier **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- review did not pass (it says: unusable)

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.


---

<!-- factory-handoff head=5d4971293a3a5912a1502d8f823d1e07e7ca7280 -->
## Factory: needs human

A person takes over this pull request. The factory stops here.

Why: the review could not be used

Commit `5d4971293a3a`. Run: https://github.com/OWNER/REPO/actions/runs/<id>

The pull request now carries `needs-human`.


---

<!-- factory-review head=5d4971293a3a5912a1502d8f823d1e07e7ca7280 -->
## Automated review: pass

Commit `5d4971293a3a`. Risk tier from the paths: **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 0 of 0 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Reviewer's summary: The roster route only answers organizers, returning 403 for other callers and 401 for unknown users, and it returns 404 for a missing workshop. The change has tests and a docs entry, and the description matches the diff. I found nothing that breaks a rule in REVIEW.md.

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=5d4971293a3a5912a1502d8f823d1e07e7ca7280 -->
## Merge policy: ready for human merge

Commit `5d4971293a3a`, tier **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>


The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.

