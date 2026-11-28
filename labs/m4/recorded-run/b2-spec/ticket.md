# Spec: the last seat is never sold twice

## Problem and users

Two learners press **Book** for the last seat of a workshop at the same moment. Today both can get
`201 Created`, so the workshop ends up with more confirmed bookings than seats. The organizer finds
out when the room is full and one learner has no chair. Users affected: learners (who are told they
have a seat and do not) and organizers (who handle the complaint).

The check-then-insert in `app/bookings.py` is the cause: the capacity count and the insert are
separate steps, so two requests can both pass the count before either inserts.

## Business rules

1. A workshop never has more confirmed bookings than its capacity.
2. When two requests for the last seat arrive at the same time, exactly one is confirmed (`201`) and
   the other is refused with `409` and the detail `This workshop is full`.
3. A user who already has a booking for a workshop and asks again is refused with `409` and the
   detail `You already booked this workshop`. This is today's behaviour and it stays: a retry never
   creates a second booking and never changes the first one. This holds when the two requests come
   at the same moment too (a double click).
4. The audit log gets a `booking_accepted` row for a booking that was confirmed, and for no other
   request. A refused request leaves no `booking_accepted` row.
5. `seats_remaining` for a workshop is its capacity minus its confirmed bookings, and is never negative.

## Non-goals

- No waiting list and no "notify me when a seat opens".
- No schema redesign. Adding a constraint or an index is allowed only if the existing database file
  of a running app keeps working without a manual migration.
- No change to API paths, request headers, response fields or status codes.
- No change to the user interface.
- No distributed locking service. If the fix assumes a single server process, the pull request says so.

## Failure cases

| Situation | Expected result |
|---|---|
| Workshop id does not exist | `404`, `Workshop not found` (unchanged) |
| Unknown or missing `X-User` | `401` (unchanged) |
| Workshop already full, one request | `409`, `This workshop is full` (unchanged) |
| Two requests, one seat, same moment | one `201`, one `409` `This workshop is full` |
| Same user twice, same moment | one `201`, one `409` `You already booked this workshop` |
| Many requests, few seats | confirmed bookings equal the capacity, never more |

## Constraints

- Files that may change: `app/bookings.py`, `app/db.py`, and new test files under `tests/`.
- `tests/known_bugs/test_last_seat.py` and every existing test must not be edited, renamed or
  weakened. Existing tests must keep passing.
- The fix must hold under `scripts/reproduce_last_seat.py`, which races two real HTTP requests
  against a real server, not only under the in-process test.
- Python 3.12, no new dependencies.

## Acceptance criteria

Each criterion names how it is checked.

**Given-When-Then examples**

1. Given workshop 3 (capacity 1) has no bookings, when alice and bob book it at the same time, then
   exactly one response is `201` and the other is `409` with detail `This workshop is full`.
   Check: `uv run pytest tests/known_bugs -q`.
2. Given workshop 3 (capacity 1) has no bookings, when alice and bob book it at the same time through
   a real server, then `GET /api/bookings?user=...` for both users shows exactly one booking for
   workshop 3. Check: `uv run python scripts/reproduce_last_seat.py` exits 0 and prints
   `ok: no overbooking`, three runs in a row.
3. Given workshop 2 (capacity 2) has no bookings, when alice, bob and carol book it at the same time,
   then exactly two are `201`, one is `409`, and `seats_remaining` is 0.
   Check: a new test under `tests/`.
4. Given alice has a confirmed booking for workshop 1, when alice books workshop 1 again, then the
   response is `409` with detail `You already booked this workshop` and alice still has exactly one
   booking for workshop 1. Check: a new test under `tests/` (the existing test only checks the status).
5. Given alice has no booking for workshop 1, when two requests from alice for workshop 1 arrive at
   the same time, then exactly one is `201`, the other is `409` with detail
   `You already booked this workshop`, and alice has exactly one booking for workshop 1.
   Check: a new test under `tests/`.
6. Given alice and bob race for workshop 3 and bob loses, when the audit log is read, then it has
   exactly one `booking_accepted` row for workshop 3 and it names the winner.
   Check: a new test under `tests/`.
7. Given the change is complete, when `uv run pytest -q` runs, then every test that passed before still
   passes. Check: the command exits 0.

**EARS statements**

- When two requests for the same workshop arrive at the same time and one seat is left, the system
  shall confirm exactly one of them and refuse the other with `409` and `This workshop is full`.
- When a user books a workshop they already booked, the system shall refuse with `409` and
  `You already booked this workshop` and leave the first booking unchanged.
- While a workshop has no seat left, the system shall refuse every further booking with `409`.
- If a booking is refused, then the system shall not write a `booking_accepted` audit row for it.
- The system shall not change any file under `tests/known_bugs/` or any existing test.
