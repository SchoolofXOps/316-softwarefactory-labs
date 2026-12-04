# Spec: Cancel a booking and pass the seat to the waiting list

<!-- Copy this file to specs/cancellation-waitlist.md in your repository and replace every
     line in angle brackets. The routes and answers in BRIEF.md are fixed: keep them as they are.
     Then: uv run python -I factory/spec_ticket.py check --spec specs/cancellation-waitlist.md -->

## Problem and users

- Users: <who has the problem: the learner who cancels, the learner who waits, the organizer>
- Today: <what happens now when a learner can no longer come>
- Why it matters: <what it costs them>

## Business rules

1. A workshop never has more confirmed bookings than its capacity, at any moment.
2. <Who is promoted when a confirmed booking is cancelled, and in which order.>
3. <Who receives a message, how many, and who does not.>
4. <What a repeated cancel does.>
5. <What cancelling a waiting entry does.>

## Non-goals

- <Something a reader might expect but this change must not do. Think about rebooking, organizer tools, notice periods, the user interface.>

## Failure cases

| Situation | Expected result |
|---|---|
| The same cancel arrives twice, or three times at once | <exact answer, and what must not change> |
| The email service fails or loses its reply while a learner is promoted | <how many messages that learner gets> |
| <another situation> | <the exact result> |

## Constraints

- Files that may change: app/bookings.py, app/main.py, docs/api.md, and new files under tests/
- Must not be edited: existing test files, tests/known_bugs/, migrations/, app/notifications.py
- Writes to the bookings table stay in app/bookings.py, in one write transaction (`Database.transaction`), as `book_seat` does.
- No schema change and no new dependency.

## Acceptance criteria

Each criterion names how it is checked. At least three; Given-When-Then or EARS ("When ..., the system shall ...").

1. Given <starting state>, when <action>, then <observable result>. Check: <test or command>.
2. Given <starting state>, when <action>, then <observable result>. Check: <test or command>.
3. Given <starting state>, when <action>, then <observable result>. Check: <test or command>.
- When <trigger>, the system shall <response>. Check: <test or command>.

## Risk tier

<low, medium or high, and why in one line>
