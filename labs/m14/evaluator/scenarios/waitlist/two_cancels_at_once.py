NAME = "two-cancels-at-once-promote-two-learners"
CATEGORY = "waitlist"
ROUNDS = 4
REQUIRES = [
    ("POST", "/api/workshops/{workshop_id}/waitlist"),
    ("DELETE", "/api/workshops/{workshop_id}/bookings"),
]


def run(ctx):
    # Workshop 2 has two seats. alice and bob hold them; carol and dave wait. Both holders
    # cancel at the same moment: both waiting learners get a seat, never more than two.
    for n in range(ROUNDS):
        ctx.fresh()
        assert ctx.book(2, "alice").status == 201
        assert ctx.book(2, "bob").status == 201
        for user in ("carol", "dave"):
            assert ctx.request("POST", "/api/workshops/2/waitlist", user).status == 201
        before = len(ctx.twin.sent)
        a, b = ctx.parallel([
            ("DELETE", "/api/workshops/2/bookings", "alice", None),
            ("DELETE", "/api/workshops/2/bookings", "bob", None),
        ])
        assert (a.status, b.status) == (200, 200), f"round {n}: {a.status} {b.status}"
        held = sorted(u for u in ("alice", "bob", "carol", "dave") if ctx.confirmed(u, 2))
        assert held == ["carol", "dave"], f"round {n}: confirmed {held}"
        assert ctx.workshop(2)["seats_remaining"] == 0, f"round {n}: seats_remaining"
        new = sorted(m["to"] for m in ctx.twin.sent[before:])
        assert new == ["carol@courseflow.example", "dave@courseflow.example"], f"round {n}: {new}"
