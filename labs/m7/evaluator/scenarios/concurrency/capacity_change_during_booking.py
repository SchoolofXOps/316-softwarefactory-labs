NAME = "capacity-lowered-while-booking"
CATEGORY = "concurrency"
ROUNDS = 6
REQUIRES = [("PATCH", "/api/workshops/{workshop_id}")]


def run(ctx):
    # Workshop 2 has two seats and alice holds one. An organizer lowers it to one seat while bob
    # books the other. Either order is fine; ending with two confirmed bookings in a workshop
    # of one seat is not.
    for n in range(ROUNDS):
        ctx.fresh()
        assert ctx.book(2, "alice").status == 201
        change, bob = ctx.parallel([
            ("PATCH", "/api/workshops/2", "olivia", {"capacity": 1}),
            ("POST", "/api/workshops/2/bookings", "bob", None),
        ])
        assert change.status in (200, 409), f"round {n}: capacity change answered {change.status}"
        assert bob.status in (201, 409), f"round {n}: bob got {bob.status}"
        w = ctx.workshop(2)
        held = len(ctx.confirmed("alice", 2)) + len(ctx.confirmed("bob", 2))
        assert held <= w["capacity"], f"round {n}: {held} confirmed, capacity {w['capacity']}"
        assert w["seats_remaining"] >= 0, f"round {n}: seats_remaining {w['seats_remaining']}"
        assert w["seats_remaining"] == w["capacity"] - held
