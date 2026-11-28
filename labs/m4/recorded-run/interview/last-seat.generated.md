# Spec: last seat double booking

## Problem and users

- Users: learners who book a workshop, and the organizer (Olivia) who runs it in the room.
- Today: when two learners book the last seat at the same moment, both can get a confirmed booking. `book_seat` in `app/bookings.py` checks the seat count with a SELECT, then INSERTs in a separate step, with no transaction or lock. Both requests can pass the check before either inserts. The workshop is then overbooked.
- Why it matters: the confirmed learner who was turned away is the case we hear about most. The organizer then has to sort it out in the room. The learner who was confirmed and then finds no seat is the worst case.

## Business rules

1. A workshop never has more confirmed bookings than its capacity.
2. When two learners race for the last seat, exactly one gets 201 and the other gets 409 with "This workshop is full".
3. A learner has at most one confirmed booking per workshop.
4. A repeated booking by the same learner gets 409 with "You already booked this workshop", including when the repeat arrives at the same moment as the first request (double click).
5. A repeated booking never creates a second booking and never changes the first booking.
6. Seats remaining is capacity minus confirmed bookings.
7. A booking for a workshop that does not exist gets 404 with "Workshop not found".
8. A request without a known `X-User` gets 401.
9. The `booking_accepted` row in `audit_log` is written only for a booking that was confirmed, never for a refused request.
10. When the database is busy or locked, the request waits for the lock as the database layer already does (10 second timeout in `app/db.py`). No new status code is returned.

## Non-goals

- No waiting list and no "notify me when a seat opens".
- No cancellation.
- No idempotency keys and no change to how a retry is identified beyond rule 4.
- No change to API paths, response fields or status codes.
- No change to the user interface (`app/templates/`).
- No schema redesign. A new index or constraint is allowed only if an existing database file keeps working without a manual migration.

## Failure cases

| Situation | Expected result |
|---|---|
| Two learners book the last seat at the same moment | One gets 201 with a confirmed booking. The other gets 409 "This workshop is full". Confirmed count stays at capacity. |
| Same learner sends the same booking twice, one after the other | First gets 201. Second gets 409 "You already booked this workshop". Only one booking row exists. |
| Same learner sends the same booking twice at the same moment (double click) | Exactly one gets 201. The other gets 409 "You already booked this workshop". Only one booking row exists. |
| Booking for workshop id that does not exist | 404 "Workshop not found". No row written. |
| Missing or unknown `X-User` | 401. No row written. |
| Workshop is full, learner has no booking yet | 409 "This workshop is full". No row written. |
| Database busy or locked during a booking | The request waits for the lock, as the database layer already does (10 second timeout). It then gets the normal result (201, 409 or 404) for its case. No new status code. |
| Refused booking (409, 404 or 401) | No `booking_accepted` audit row is written. |

## Constraints

- Files that may change: `app/bookings.py`, `app/db.py`, and new test files under `tests/`.
- Must not be edited: `tests/known_bugs/test_last_seat.py` (stays exactly as written); every existing test in `tests/` (no edit, rename or weakening); `scripts/reproduce_last_seat.py`; `app/main.py`; `app/templates/`; `README.md`.
- The fix must hold on a real server: `uv run python scripts/reproduce_last_seat.py` exits 0 on three runs in a row.
- Keep the existing SQLite helper and the current database file working without a manual migration.

## Acceptance criteria

Each criterion names how it is checked. Replace every `<...>`.

**Given-When-Then examples**

1. Given the seeded workshop 3 with capacity 1 and no bookings, when alice and bob POST to `/api/workshops/3/bookings` at the same moment, then exactly one response is 201, the other is 409, and the confirmed count is 1. Check: `uv run pytest tests/known_bugs/test_last_seat.py`.
2. Given workshop 2 with capacity 2 and alice already booked, when alice sends the same POST a second time, then the response is 409 with detail "You already booked this workshop" and alice still has exactly one booking row for workshop 2. Check: a new test in `tests/` that asserts the status, the detail and the row count.
3. Given alice's first POST for workshop 1 succeeded, when alice sends two identical POSTs at the same moment, then exactly one is 201 and the other is 409 with detail "You already booked this workshop". Check: a new test in `tests/` using `asyncio.gather`.
4. Given an existing `courseflow.db` file created before this change, when the app starts on it, then it serves `/api/workshops` and accepts a booking with no manual migration. Check: a new test in `tests/` that opens a database created with the current schema and books a seat.
5. Given the starter app, when the reproduce script runs against a fresh server, then it exits 0 on three runs in a row. Check: `uv run python scripts/reproduce_last_seat.py` run three times, each exit code 0.
6. Given the full suite, when tests run, then every existing test still passes unedited. Check: `uv run pytest` and `uv run ruff check`.

**EARS statements**

- When two requests for the last seat of a workshop arrive at the same moment, the system shall confirm exactly one booking and answer the other with 409 "This workshop is full".
- When a learner sends a booking for a workshop they already booked, including a repeat at the same moment, the system shall answer 409 "You already booked this workshop" and shall not create or change any booking row.
- If the workshop does not exist, then the system shall answer 404 "Workshop not found" and shall write no booking row.
- When a booking is confirmed, the system shall write one `booking_accepted` audit row for it; when a booking is refused, the system shall write no `booking_accepted` audit row.
- While the database is locked by another request, the system shall wait for the lock and shall not return a new status code.

**Additional Given-When-Then examples**

7. Given a confirmed booking attempt for workshop 1 by bob, when the request completes, then `audit_log` has exactly one `booking_accepted` row for bob and workshop 1. Check: a new test in `tests/` that counts the rows.
8. Given workshop 3 is full after alice's booking, when bob's request is refused with 409, then `audit_log` has no `booking_accepted` row for bob and workshop 3. Check: a new test in `tests/` that counts the rows.
9. Given another request holds the database lock briefly, when a booking is sent, then it completes with its normal status (201, 409 or 404) and no 503 or other new status is returned. Check: a new test in `tests/` that holds a write lock in a second connection for under the 10 second timeout.
