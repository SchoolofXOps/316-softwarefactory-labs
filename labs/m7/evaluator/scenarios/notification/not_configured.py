NAME = "no-email-url-means-no-email-and-no-failure"
CATEGORY = "notification"
EMAIL = False


def run(ctx):
    r = ctx.book(1, "alice")
    assert r.status == 201
    assert ctx.twin.attempts == 0 and ctx.twin.sent == []
    assert len(ctx.confirmed("alice", 1)) == 1
