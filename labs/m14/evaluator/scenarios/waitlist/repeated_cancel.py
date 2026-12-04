NAME = "a-repeated-cancel-changes-nothing"
CATEGORY = "waitlist"
REQUIRES = [
    ("POST", "/api/workshops/{workshop_id}/waitlist"),
    ("DELETE", "/api/workshops/{workshop_id}/bookings"),
]


def confirmed_users(ctx, workshop_id):
    return sorted(u for u in ("alice", "bob", "carol", "dave") if ctx.confirmed(u, workshop_id))


def run(ctx):
    # A client that times out sends the cancel again. The retry must not promote a second
    # learner, must not send a second message, and must answer 200.
    assert ctx.book(3, "alice").status == 201
    for user in ("bob", "carol"):
        assert ctx.request("POST", "/api/workshops/3/waitlist", user).status == 201
    before = len(ctx.twin.sent)
    first = ctx.request("DELETE", "/api/workshops/3/bookings", "alice")
    again = ctx.request("DELETE", "/api/workshops/3/bookings", "alice")
    assert first.status == 200, f"first cancel answered {first.status}"
    assert again.status == 200, f"repeated cancel answered {again.status}"
    assert again.json["promoted"] is None, f"the repeat promoted {again.json['promoted']!r}"
    assert confirmed_users(ctx, 3) == ["bob"], f"confirmed after the repeat: {confirmed_users(ctx, 3)}"
    assert ctx.workshop(3)["seats_remaining"] == 0, "seats_remaining went below zero or up"
    new = [m["to"] for m in ctx.twin.sent[before:]]
    assert new == ["bob@courseflow.example"], f"messages after the repeat: {new}"

    # The same retry sent three times at once.
    ctx.fresh()
    assert ctx.book(3, "alice").status == 201
    for user in ("bob", "carol", "dave"):
        assert ctx.request("POST", "/api/workshops/3/waitlist", user).status == 201
    before = len(ctx.twin.sent)
    answers = ctx.parallel([("DELETE", "/api/workshops/3/bookings", "alice", None)] * 3)
    assert [a.status for a in answers] == [200, 200, 200], [a.status for a in answers]
    promoted = [a.json["promoted"]["user_id"] for a in answers if a.json["promoted"]]
    assert promoted == ["bob"], f"promoted by three parallel cancels: {promoted}"
    assert confirmed_users(ctx, 3) == ["bob"], f"confirmed: {confirmed_users(ctx, 3)}"
    new = [m["to"] for m in ctx.twin.sent[before:]]
    assert new == ["bob@courseflow.example"], f"messages: {new}"
