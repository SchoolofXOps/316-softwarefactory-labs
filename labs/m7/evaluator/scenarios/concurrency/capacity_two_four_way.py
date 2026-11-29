NAME = "two-seats-four-way"
CATEGORY = "concurrency"
ROUNDS = 6
USERS = ["alice", "bob", "carol", "dave"]


def run(ctx):
    for n in range(ROUNDS):
        ctx.fresh()
        responses = ctx.parallel([("POST", "/api/workshops/2/bookings", u, None) for u in USERS])
        codes = sorted(r.status for r in responses)
        assert codes == [201, 201, 409, 409], f"round {n}: statuses {codes}"
        held = sum(len(ctx.confirmed(u, 2)) for u in USERS)
        assert held == 2, f"round {n}: {held} confirmed for two seats"
        assert ctx.workshop(2)["seats_remaining"] == 0
