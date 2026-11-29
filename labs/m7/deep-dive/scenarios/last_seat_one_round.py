NAME = "last-seat-five-way-one-round"
CATEGORY = "concurrency"
USERS = ["alice", "bob", "carol", "dave", "olivia"]


def run(ctx):
    # One round, so that repeat.py can count how often a single round passes.
    responses = ctx.parallel([("POST", "/api/workshops/3/bookings", u, None) for u in USERS])
    codes = sorted(r.status for r in responses)
    assert codes == [201, 409, 409, 409, 409], f"statuses {codes}"
