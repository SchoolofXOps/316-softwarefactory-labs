NAME = "one-message-for-a-promotion-when-the-email-service-misbehaves"
CATEGORY = "waitlist"
REQUIRES = [
    ("POST", "/api/workshops/{workshop_id}/waitlist"),
    ("DELETE", "/api/workshops/{workshop_id}/bookings"),
]

PLANS = [
    {"fail_next": 2},                       # two 500s, then fine
    {"lose_reply_next": 1},                 # accepted, reply lost: the retry must not duplicate
]


def run(ctx):
    for plan in PLANS:
        ctx.fresh()
        assert ctx.book(3, "alice").status == 201
        r = ctx.request("POST", "/api/workshops/3/waitlist", "bob")
        assert r.status == 201, f"{plan}: joining answered {r.status}"
        bob_id = r.json["id"]
        ctx.twin.faults(**plan)
        r = ctx.request("DELETE", "/api/workshops/3/bookings", "alice")
        assert r.status == 200, f"{plan}: cancel answered {r.status}"
        mine = [m for m in ctx.twin.sent if m["to"] == "bob@courseflow.example"]
        assert len(mine) == 1, f"{plan}: {len(mine)} messages for one promotion"
        assert mine[0]["key"] == f"booking-{bob_id}", f"{plan}: key {mine[0]['key']!r}"
