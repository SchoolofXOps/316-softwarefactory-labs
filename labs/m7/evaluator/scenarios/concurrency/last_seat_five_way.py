NAME = "last-seat-five-way"
CATEGORY = "concurrency"
ROUNDS = 8
USERS = ["alice", "bob", "carol", "dave", "olivia"]


def run(ctx):
    # Five learners press Book for the one seat of workshop 3 at the same moment. Many rounds,
    # each on a new database: a race is a probability, not a certainty.
    for n in range(ROUNDS):
        ctx.fresh()
        responses = ctx.parallel([("POST", "/api/workshops/3/bookings", u, None) for u in USERS])
        codes = sorted(r.status for r in responses)
        assert codes == [201, 409, 409, 409, 409], f"round {n}: statuses {codes}"
        assert ctx.workshop(3)["seats_remaining"] == 0, f"round {n}: seats_remaining"
        held = sum(len(ctx.confirmed(u, 3)) for u in USERS)
        assert held == 1, f"round {n}: {held} confirmed bookings for one seat"
