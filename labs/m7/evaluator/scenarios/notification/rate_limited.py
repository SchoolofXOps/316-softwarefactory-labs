import time

NAME = "a-rate-limited-send-is-retried-after-the-wait"
CATEGORY = "notification"


def run(ctx):
    ctx.twin.faults(rate_limit_max=1, rate_limit_window_s=1)
    assert ctx.book(1, "alice").status == 201
    start = time.monotonic()
    r = ctx.book(1, "bob")  # the second send within the window gets 429 with Retry-After
    assert r.status == 201
    assert sorted(m["to"] for m in ctx.twin.sent) == [
        "alice@courseflow.example", "bob@courseflow.example"], "the rate-limited message was lost"
    assert time.monotonic() - start < 10
