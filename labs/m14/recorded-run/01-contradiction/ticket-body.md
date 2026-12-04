### Problem and users

A learner who can no longer attend has no way to give up a seat, and learners who wanted a full workshop never hear that a seat came free. Support asked for this ticket after two complaints in one week; the organizers asked for the part about releasing seats by hand.

### Business rules

1. A workshop never has more confirmed bookings than its capacity.
2. A cancelled booking frees its seat.
3. Organizers decide who gets a freed seat.

### Non-goals

- No rebooking after a cancel.
- No change to the booking page.

### Failure cases

| Situation | Expected result |
|---|---|
| The cancel is sent twice | 200, and nothing changes the second time |

### Acceptance criteria

1. When a learner cancels a confirmed booking, the system shall promote the earliest waiting learner.
2. Given alice cancelled her booking of workshop 3, when she sends the same cancel again, then the answer is 200 and no booking changes.
3. When a learner joins the waiting list of a full workshop, the system shall answer 201 with a waiting booking.
4. When a learner cancels a confirmed booking, the system shall not promote any waiting learner until an organizer releases the seat.

### Files that may change

app/bookings.py, app/main.py, docs/api.md, and new files under tests/

### Depends on

_No response_

### Risk tier

medium: a behaviour change that existing tests cover
