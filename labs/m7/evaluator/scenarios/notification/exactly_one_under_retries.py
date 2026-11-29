NAME = "one-confirmation-per-booking-when-the-email-service-misbehaves"
CATEGORY = "notification"

PLANS = [
    {"fail_next": 2},                       # two 500s, then fine
    {"lose_reply_next": 1},                 # accepted, reply lost: the retry must not duplicate
    {"fail_next": 1, "lose_reply_next": 1}, # a failure, then an accepted-and-lost
    {"rate_limit_max": 1, "rate_limit_window_s": 1},  # the first booking uses the allowance
]


def run(ctx):
    for plan in PLANS:
        ctx.fresh()
        ctx.twin.faults(**plan)
        if "rate_limit_max" in plan:
            assert ctx.book(1, "bob").status == 201  # takes the one allowed send
        r = ctx.book(1, "alice")
        assert r.status == 201, f"{plan}: booking answered {r.status}"
        mine = [m for m in ctx.twin.sent if m["to"] == "alice@courseflow.example"]
        assert len(mine) == 1, f"{plan}: {len(mine)} messages for one booking"
        assert mine[0]["key"] == f"booking-{r.json['id']}", f"{plan}: key {mine[0]['key']!r}"
        assert "Python Basics" in (mine[0]["subject"] or ""), f"{plan}: subject {mine[0]['subject']!r}"
