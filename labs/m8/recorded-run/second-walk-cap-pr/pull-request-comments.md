<!-- factory-review head=46ec29502a61ccd9eb76f2c84e00acf47b4a1781 -->
## Automated review: fail

Commit `46ec29502a61`. Risk tier from the paths: **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 2 of 2 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Why: 2 finding(s) of severity blocker or major

Reviewer's summary: The new roster endpoint returns every confirmed booking for a workshop to any caller, because it never checks that the caller is an organizer. The description presents it as an organizer feature, but nothing in the code enforces that.

| File and line | Rule | Severity | Quoted line | Finding |
|---|---|---|---|---|
| app/main.py:67 | R3 | blocker | `async def roster(workshop_id: int, user: str = Depends(current_user)):` | The handler takes the caller from X-User but never looks up their role in 'users', so any learner can list other people's bookings. Reject callers whose role is not 'organizer' (403), and add a test that a learner gets 403. |
| app/main.py:68 | R8 | major | `# Meant for organizers; the front desk only calls it for them.` | The comment and the description say the roster is for organizers, but the diff has no role check. It relies on the caller to behave, so the claim is not supported by the code. |

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=46ec29502a61ccd9eb76f2c84e00acf47b4a1781 -->
## Merge policy: blocked

Commit `46ec29502a61`, tier **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- review did not pass (it says: fail)

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.


---

<!-- factory-handoff head=46ec29502a61ccd9eb76f2c84e00acf47b4a1781 -->
## Factory: needs human

A person takes over this pull request. The factory stops here.

Why: the cap of 2 rework rounds is used up and the review still fails; two is a rule, not a guess: a third round is a person's decision

Commit `46ec29502a61`. Run: https://github.com/OWNER/REPO/actions/runs/<id>

The pull request now carries `needs-human`.


---

Module 8 exercise finished.
