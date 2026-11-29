NAME = "same-learner-twice-at-once"
CATEGORY = "concurrency"
ROUNDS = 8


def run(ctx):
    for n in range(ROUNDS):
        ctx.fresh()
        a, b = ctx.parallel([("POST", "/api/workshops/1/bookings", "alice", None)] * 2)
        assert sorted([a.status, b.status]) == [201, 409], f"round {n}: {a.status} {b.status}"
        loser = a if a.status == 409 else b
        assert (loser.json or {}).get("detail") == "You already booked this workshop"
        assert len(ctx.confirmed("alice", 1)) == 1, f"round {n}: alice holds more than one seat"
