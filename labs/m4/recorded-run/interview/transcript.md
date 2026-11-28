## Request

Sometimes two people get the last seat in a workshop. Please fix it.

## Agent

Found it. `book_seat` in `app/bookings.py` checks remaining seats with a SELECT, then INSERTs in a separate step, with no transaction or lock. Two requests can both pass the check before either inserts. The repo already has the failing test, `tests/known_bugs/test_last_seat.py`, and `scripts/reproduce_last_seat.py`, which overbooks almost every run.

Who gets hurt most when this happens: the learner who was confirmed but finds no seat, the organizer who has to fix the room, or the learner who was turned away?

## Author

The learner who was confirmed and then finds no seat is the worst case, and the organizer then has to sort it out in the room. Both matter, but the confirmed learner who gets turned away is the one we hear about.

## Agent

Got it: the confirmed learner who is then turned away is the case that matters most. Code already answers one thing: a second POST from the same learner returns 409 "You already booked this workshop". The open decision is a retry after a timeout or double-click, where the first request actually succeeded and the client never saw the response. Should that retry get back the booking it already made (201, same booking id), or still get 409?

## Author

Keep today's behaviour: the retry still gets 409 with 'You already booked this workshop'. It must never create a second booking and never change the first one. That also holds when the two requests arrive at the same moment, like a double click.

## Agent

Noted: same 409 and same first booking, including the simultaneous double-click case. One more decision the code can't make: should this fix change anything visible outside the booking rule? For example, the response body or status codes of the existing endpoints, the database schema, or the log lines. Or should it touch only `book_seat` and its storage, with every existing API and log output staying exactly as it is?

## Author

Only the booking rule and its storage. No change to API paths, response fields or status codes, no change to the user interface, and no schema redesign. A new index or constraint is acceptable only if an existing database file keeps working without a manual migration. No waiting list, nothing like 'notify me when a seat opens'.

## Agent

Understood: the change stays inside the booking rule and its storage, with no API, UI or schema-redesign changes, and no waiting list. One last decision: the known-bug test in `tests/known_bugs/test_last_seat.py` describes the correct behaviour. Should it stay exactly as written, so it is the judge of the fix, and must the change not edit it, or may it be changed if you find a real mistake in it?

## Author

It stays exactly as written and no existing test may be edited, renamed or weakened. The fix must also hold on a real server: scripts/reproduce_last_seat.py has to exit 0 three runs in a row. Only app/bookings.py, app/db.py and new test files may change.

## Agent

I have enough.

Spec written: `specs/last-seat-race.md`

Assumptions:
- Double-click rule: I read your retry answer as "exactly one 201, the other 409", since the first booking must still succeed.
- Storage: I assumed a constraint or index is not required, so the fix can stay in `app/bookings.py` and `app/db.py`.
- Two items are under Open questions, not decided: the database-busy answer (503 would conflict with "no status code change") and whether the `booking_accepted` audit row is written only on success.

## Author

On the two open questions: the booking_accepted audit row is written only for a booking that was confirmed, never for a refused request. For a busy database, no new status code: the request waits for the lock the way the database layer already does. Please settle both in the spec and remove the Open questions section.

## Agent

Both questions are settled in `specs/last-seat-race.md`, and the Open questions section is gone.

- **Audit row:** `booking_accepted` is written only for a confirmed booking. A refused request (409, 404 or 401) writes no such row. This is business rule 9, a failure-table row, an EARS statement, and Given-When-Then example 8.
- **Busy database:** the request waits for the lock under the existing 10-second timeout and then gets its normal result. No new status code. This is business rule 10, a failure-table row, an EARS statement, and Given-When-Then example 9.

I also added Given-When-Then examples 7 to 9 for the audit and busy-database rules, each with a `Check:` line naming a new test. I did not run anything, since this task is spec-only.
