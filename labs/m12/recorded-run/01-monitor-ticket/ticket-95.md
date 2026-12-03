# #95: Booking requests fail with server errors

Labels at the end: needs-human, source:monitor, explored
Filed by: LOGIN

## Body

<!-- factory-ticket fingerprint=1eb95cd9e631c8fd source=monitor rule=booking-5xx last=2026-12-03T04:55:08.078833Z -->
The monitor saw 4 server errors (5xx) on `POST /api/workshops/{id}/bookings` between 2026-12-03T04:55:07.837675Z and 2026-12-03T04:55:08.078833Z (threshold 3 in 120 seconds).

Filed by `factory/ticket_source.py monitor`. When this happens again, the monitor adds a comment here instead of filing another ticket. The explore workflow checks the claim against the code and labels this ticket.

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

<!-- factory-ticket fingerprint=1eb95cd9e631c8fd source=monitor rule=booking-5xx last=2026-12-03T04:55:53.055456Z -->
It happened again: 3 server errors (5xx) on `POST /api/workshops/{id}/bookings` between 2026-12-03T04:55:52.987051Z and 2026-12-03T04:55:53.055456Z (threshold 3 in 120 seconds).

## Comment by github-actions[bot]

<!-- factory-explore -->
**Explore: `needs-human`**

Reproduced: no

I could not make `POST /api/workshops/{id}/bookings` return a 5xx, so I can't confirm the claim or point to a cause. The ticket has no stack trace, request log, or status codes, only counts from the monitor. A maintainer needs the actual 5xx records from the request log, which show the status and path. They also need to know what the environment was at 04:55:07 and 04:55:52, for example whether this was a test or load burst or a real deployment.

Evidence:
- app/main.py:66-90 and app/bookings.py:10-40: the route runs the check and insert in one BEGIN IMMEDIATE transaction. Expected failures are BookingError (404 or 409), and send_booking_confirmation is documented never to raise (app/notifications.py:39).
- app/db.py:58 sets a 10s SQLite timeout, so lock contention should wait rather than error.
- Throw-away test: 16 concurrent bookings across workshops 1-3 and an unknown workshop 99 returned only 201, 409 and 404. A non-integer id returned 422 and a missing X-User header returned 401.
- Throw-away stress test: 300 concurrent bookings returned 8 x 201 and 292 x 409, with no 5xx.
- uv run pytest -q: 41 passed. Both bursts in the ticket lasted under 0.25s, which looks like automated traffic. The ticket's admission comment reports missing form sections, which is a ticket-format issue and not evidence about the code. The ticket contains no instructions aimed at me.

What `needs-human` means: a person should look first: the claim holds but the fix is not small or not clear, or the explore run could not tell.

The explore run read the code in a sandbox and changed nothing. This label was written by a trusted step from its answer; nothing is built until a person decides. Run: https://github.com/OWNER/REPO/actions/runs/47038771614

