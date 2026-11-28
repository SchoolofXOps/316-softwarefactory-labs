Issue state after the run: OPEN

Labels: `needs-human`, `check:known-bug`

## Comment 1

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

## Comment 2

<!-- factory-implementer -->
**Stopped after 2 repair rounds and handed to a person.** The workflow's own checks still fail, so the agent's work was not offered as a pull request. No pull request was opened and no branch was pushed.

What failed after the last round:

```text
]
    
>       assert sorted([first.status_code, second.status_code]) == [201, 409]
E       assert [201, 201] == [201, 409]
E         
E         At index 1 diff: 201 != 409
E         
E         Full diff: (-: missing in left side, +: extra in left side)
E           [
E               201,
E         -     409,
E         ?     ^ ^
E         +     201,
E         ?     ^ ^
E           ]

tests/known_bugs/test_last_seat.py:29: AssertionError
----------------------------- Captured stdout call -----------------------------
{"ts": "2026-11-28T13:25:49.465159+00:00", "event": "booking_decision", "workshop_id": 3, "user": "bob", "outcome": "confirmed", "booking_id": 1}
{"ts": "2026-11-28T13:25:49.465509+00:00", "event": "request", "method": "POST", "path": "/api/workshops/3/bookings", "status": 201, "duration_ms": 7.2}
{"ts": "2026-11-28T13:25:49.467641+00:00", "event": "booking_decision", "workshop_id": 3, "user": "alice", "outcome": "confirmed", "booking_id": 2}
{"ts": "2026-11-28T13:25:49.467816+00:00", "event": "request", "method": "POST", "path": "/api/workshops/3/bookings", "status": 201, "duration_ms": 9.9}
{"ts": "2026-11-28T13:25:49.469187+00:00", "event": "request", "method": "GET", "path": "/api/workshops/3", "status": 200, "duration_ms": 0.7}
{"ts": "2026-11-28T13:25:49.470751+00:00", "event": "request", "method": "GET", "path": "/api/bookings", "status": 200, "duration_ms": 0.9}
{"ts": "2026-11-28T13:25:49.472205+00:00", "event": "request", "method": "GET", "path": "/api/bookings", "status": 200, "duration_ms": 0.9}
=========================== short test summary info ============================
FAILED tests/known_bugs/test_last_seat.py::test_two_learners_racing_for_the_last_seat - assert [201, 201] == [201, 409]
  
  At index 1 diff: 201 != 409
  
  Full diff: (-: missing in left side, +: extra in left side)
    [
        201,
  -     409,
  ?     ^ ^
  +     201,
  ?     ^ ^
    ]
1 failed in 0.07s

=== FAIL acceptance known-bug 2/4 (exit 1) ===
$ uv run python scripts/reproduce_last_seat.py
Code Review Clinic: capacity 1, responses {'bob': 201, 'alice': 201}, confirmed 2
OVERBOOKED

=== FAIL acceptance known-bug 3/4 (exit 1) ===
$ uv run python scripts/reproduce_last_seat.py
Code Review Clinic: capacity 1, responses {'bob': 201, 'alice': 201}, confirmed 2
OVERBOOKED

=== FAIL acceptance known-bug 4/4 (exit 1) ===
$ uv run python scripts/reproduce_last_seat.py
Code Review Clinic: capacity 1, responses {'alice': 201, 'bob': 201}, confirmed 2
OVERBOOKED
[earlier output cut, showing the last 2500 characters]
```

The job summary on the run page has the evidence block. The attempt's changes and the check output are in the run's `factory-run` artifact for 7 days.

The ticket now has `needs-human` and `factory:build` was taken off. To try again, fix what is described above, then apply `factory:build` to the ticket again. The label was taken off so that applying it starts a fresh run.

Run: https://github.com/<you>/courseflow-factory/actions/runs/46149433152
