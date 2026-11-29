NAME = "cancel-and-rebook-at-once"
CATEGORY = "concurrency"
ROUNDS = 6
REQUIRES = [("DELETE", "/api/workshops/{workshop_id}/bookings")]


def run(ctx):
    # alice holds the only seat of workshop 3 and cancels while bob and carol both try to book it.
    # Whatever the order, at most one of them ends up with the seat, and if neither got it in
    # the race the seat is free afterwards and one of them can rebook it.
    for n in range(ROUNDS):
        ctx.fresh()
        assert ctx.book(3, "alice").status == 201
        cancel, bob, carol = ctx.parallel([
            ("DELETE", "/api/workshops/3/bookings", "alice", None),
            ("POST", "/api/workshops/3/bookings", "bob", None),
            ("POST", "/api/workshops/3/bookings", "carol", None),
        ])
        assert cancel.status == 200, f"round {n}: cancel answered {cancel.status}"
        assert {bob.status, carol.status} <= {201, 409}, f"round {n}: {bob.status} {carol.status}"
        held = [u for u in ("alice", "bob", "carol") if ctx.confirmed(u, 3)]
        assert len(held) <= 1, f"round {n}: {held} all hold the one seat"
        if not held:
            assert ctx.workshop(3)["seats_remaining"] == 1, f"round {n}: seat not freed"
            assert ctx.book(3, "bob").status == 201, f"round {n}: rebook refused"
        assert ctx.workshop(3)["seats_remaining"] == 0
        assert ctx.book(3, "dave").status == 409, f"round {n}: a later learner got the seat"
