# #96: Feedback: the my bookings page does not show the

Labels at the end: needs-human, explored, source:feedback, easy
Filed by: LOGIN

## Body

<!-- factory-ticket fingerprint=d51664667ca9fd38 source=feedback ids=1,2 -->
Feedback from the button on `/bookings` (2 report(s), ids 1,2). What the person wrote:

```text
The My bookings page does not show the date of the workshop, so I cannot tell which session I booked.
```

Filed by `factory/ticket_source.py feedback`. The same feedback again becomes a comment here. The explore workflow checks the claim against the code and labels this ticket.

## Comment by github-actions[bot]

<!-- factory-admission -->
**Admission: needs a human.** This ticket is not ready to build.

Missing or empty:
- Problem and users
- Business rules
- Non-goals
- Acceptance criteria
- Files that may change
- Risk tier

Why:
- no form sections found: admission reads tickets created with the factory ticket form (### headings). A spec or pointer file is given to the wrapper by a maintainer; it does not pass through admission.



## Comment by LOGIN

<!-- factory-ticket fingerprint=d51664667ca9fd38 source=feedback ids=4 -->
1 more report(s) of the same feedback (ids 4).

## Comment by github-actions[bot]

<!-- factory-explore -->
**Explore: `easy`**

Reproduced: yes

The claim holds. `GET /api/bookings` doesn't select the workshop date, and the `/bookings` page only renders title and status. The fix is to add `w.starts_on` to the query and show it in the template. It needs no schema change, because `workshops.starts_on` already exists. The ticket text is only user feedback with no instructions aimed at me. The admission comment says the ticket lacks form sections, but that doesn't change the code claim.

Evidence:
- app/main.py:97 the SELECT returns b.id, workshop_id, workshop_title, user_id and status, with no w.starts_on
- app/templates/bookings.html:16 row text is `${b.workshop_title} (${b.status})`, with no date
- app/db.py:15 workshops.starts_on already exists, e.g. '2026-03-10'
- A throw-away test booked a seat as alice and called GET /api/bookings. The response had no starts_on key, so the assertion failed (1 failed). I deleted the test afterwards.

Files: `app/main.py`, `app/templates/bookings.html`

What `easy` means: the claim holds and the fix looks small and contained. A person can add `factory:build` to send it to the factory.

The explore run read the code in a sandbox and changed nothing. This label was written by a trusted step from its answer; nothing is built until a person decides. Run: https://github.com/OWNER/REPO/actions/runs/47039134860

