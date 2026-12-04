NAME = "cancel-promotes-the-earliest-waiting-learner"
CATEGORY = "waitlist"
REQUIRES = [
    ("POST", "/api/workshops/{workshop_id}/waitlist"),
    ("DELETE", "/api/workshops/{workshop_id}/bookings"),
]


def statuses(ctx, user, workshop_id):
    rows = ctx.request("GET", f"/api/bookings?user={user}").json or []
    return [b["status"] for b in rows if b["workshop_id"] == workshop_id]


def run(ctx):
    # Workshop 3 has one seat. alice holds it; bob, then carol, then dave wait for it.
    assert ctx.book(3, "alice").status == 201
    waiting = {}
    for user in ("bob", "carol", "dave"):
        r = ctx.request("POST", "/api/workshops/3/waitlist", user)
        assert r.status == 201, f"{user} joining the list answered {r.status}"
        assert r.json["status"] == "waiting", f"{user} joined with status {r.json['status']!r}"
        waiting[user] = r.json["id"]
    assert ctx.workshop(3)["seats_remaining"] == 0, "a waiting entry took a seat"
    before = len(ctx.twin.sent)
    r = ctx.request("DELETE", "/api/workshops/3/bookings", "alice")
    assert r.status == 200, f"cancel answered {r.status}"
    assert r.json["booking"]["status"] == "cancelled", f"booking {r.json['booking']!r}"
    assert r.json["promoted"]["user_id"] == "bob", f"promoted {r.json['promoted']!r}"
    assert statuses(ctx, "alice", 3) == ["cancelled"], statuses(ctx, "alice", 3)
    assert statuses(ctx, "bob", 3) == ["confirmed"], statuses(ctx, "bob", 3)
    assert statuses(ctx, "carol", 3) == ["waiting"], statuses(ctx, "carol", 3)
    assert statuses(ctx, "dave", 3) == ["waiting"], statuses(ctx, "dave", 3)
    assert ctx.workshop(3)["seats_remaining"] == 0, "the seat was released instead of passed on"
    new = ctx.twin.sent[before:]
    assert [m["to"] for m in new] == ["bob@courseflow.example"], f"messages {new!r}"
    assert new[0]["key"] == f"booking-{waiting['bob']}", f"key {new[0]['key']!r}"
    assert "Code Review Clinic" in (new[0]["subject"] or ""), f"subject {new[0]['subject']!r}"
