NAME = "leaving-the-waiting-list-promotes-nobody"
CATEGORY = "waitlist"
REQUIRES = [
    ("POST", "/api/workshops/{workshop_id}/waitlist"),
    ("DELETE", "/api/workshops/{workshop_id}/bookings"),
]


def run(ctx):
    # carol leaves the list: nobody is promoted and nobody gets a message. When alice then
    # cancels, the seat goes to bob, and carol is not brought back.
    assert ctx.book(3, "alice").status == 201
    for user in ("carol", "bob"):
        assert ctx.request("POST", "/api/workshops/3/waitlist", user).status == 201
    before = len(ctx.twin.sent)
    r = ctx.request("DELETE", "/api/workshops/3/bookings", "carol")
    assert r.status == 200, f"leaving the list answered {r.status}"
    assert r.json["promoted"] is None, f"leaving the list promoted {r.json['promoted']!r}"
    assert ctx.confirmed("alice", 3), "alice lost her seat when carol left the list"
    assert ctx.twin.sent[before:] == [], f"messages: {ctx.twin.sent[before:]!r}"
    r = ctx.request("DELETE", "/api/workshops/3/bookings", "alice")
    assert r.status == 200 and r.json["promoted"]["user_id"] == "bob", f"{r.status} {r.json!r}"
    assert not ctx.confirmed("carol", 3), "carol got a seat after she left the list"
    # Nobody booked, nobody to cancel.
    assert ctx.request("DELETE", "/api/workshops/3/bookings", "dave").status == 404
