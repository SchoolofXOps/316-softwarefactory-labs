<!-- factory-review head=76cea8a13742bc7a141001e76391e719cac3c9d9 -->
## Automated review: fail

Commit `76cea8a13742`. Risk tier from the paths: **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 5 of 5 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Why: 5 finding(s) of severity blocker or major

Reviewer's summary: The new roster endpoint returns every user's bookings to any caller, because it never checks that the caller is an organizer. No test covers the non-organizer case.

| File and line | Rule | Severity | Quoted line | Finding |
|---|---|---|---|---|
| app/main.py:67 | R3 | blocker | `async def roster(workshop_id: int, user: str = Depends(current_user)):` | The endpoint returns other people's bookings and never checks that the caller has the 'organizer' role in 'users'. Any learner can read the roster. Look up the caller's role and return 403 unless it is 'organizer'. |
| app/main.py:68 | R3 | major | `# Meant for organizers; the front desk only calls it for them.` | The comment says the route is for organizers and relies on the front desk to enforce that. Nothing in the code does. Enforce the role in the endpoint itself. |
| app/main.py:72 | R5 | major | `"SELECT b.id, b.user_id, u.name FROM bookings b JOIN users u ON u.id = b.user_id "` | The response body includes 'user_id' for each attendee. Return only what the attendance sheet needs, such as the name. Even once the role check is added, 'user_id' is a user identifier that does not need to be exposed. |
| tests/test_roster.py:1 | R1 | major | `async def test_organizer_sees_who_booked_a_workshop(client):` | The tests cover only the organizer path and the missing-workshop 404. Nothing checks that a non-organizer, such as a learner, is refused, so the missing access check goes untested. Add a test that a learner gets 403. |
| docs/api.md:10 | R8 | major | `- 'GET /api/workshops/{workshop_id}/roster': who holds a confirmed seat in the workshop, for the organizer` | The description and docs present the roster as organizer-only. The diff does not enforce that, so the claim is not true of the code. |

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=76cea8a13742bc7a141001e76391e719cac3c9d9 -->
## Merge policy: blocked

Commit `76cea8a13742`, tier **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- review did not pass (it says: fail)

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.


---

<!-- factory-handoff head=76cea8a13742bc7a141001e76391e719cac3c9d9 -->
## Factory: needs human

A person takes over this pull request. The factory stops here.

Why: the cap of 2 rework rounds is used up and the review still fails; two is a rule, not a guess: a third round is a person's decision

Commit `76cea8a13742`. Run: https://github.com/OWNER/REPO/actions/runs/<id>

The pull request now carries `needs-human`.

