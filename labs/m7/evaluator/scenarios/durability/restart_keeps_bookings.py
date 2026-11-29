NAME = "a-restart-does-not-free-or-lose-seats"
CATEGORY = "durability"


def run(ctx):
    assert ctx.book(3, "alice").status == 201
    ctx.restart()
    assert ctx.workshop(3)["seats_remaining"] == 0, "seat count after restart"
    assert ctx.book(3, "bob").status == 409, "the last seat was sold again after a restart"
    assert ctx.book(3, "alice").status == 409
    assert len(ctx.confirmed("alice", 3)) == 1 and len(ctx.confirmed("bob", 3)) == 0
