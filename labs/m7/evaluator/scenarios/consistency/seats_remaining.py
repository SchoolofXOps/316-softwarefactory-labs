NAME = "seats-remaining-agrees-with-bookings"
CATEGORY = "consistency"


def run(ctx):
    for user in ("alice", "bob"):
        assert ctx.book(2, user).status == 201
    assert ctx.book(2, "carol").status == 409
    listed = {w["id"]: w for w in ctx.request("GET", "/api/workshops").json}
    one = ctx.workshop(2)
    assert one["seats_remaining"] == 0 == listed[2]["seats_remaining"]
    assert listed[1]["seats_remaining"] == listed[1]["capacity"]
    assert all(w["seats_remaining"] >= 0 for w in listed.values())
    assert len(ctx.confirmed("carol")) == 0, "a refused learner holds a booking"
    assert [b["workshop_id"] for b in ctx.confirmed("alice")] == [2]
