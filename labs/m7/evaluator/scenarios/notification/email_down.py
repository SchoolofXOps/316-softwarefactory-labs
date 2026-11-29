import time

NAME = "booking-survives-an-email-outage"
CATEGORY = "notification"


def run(ctx):
    ctx.twin.faults(down=True)
    start = time.monotonic()
    r = ctx.book(1, "alice")
    took = time.monotonic() - start
    assert r.status == 201, f"booking answered {r.status} while the email service was down"
    assert took < 15, f"booking took {took:.1f}s while the email service was down"
    assert len(ctx.confirmed("alice", 1)) == 1, "the booking was not kept"
    assert ctx.twin.sent == []
    assert ctx.twin.attempts >= 1, "no attempt was made to send"
    assert ctx.twin.attempts <= 3, f"{ctx.twin.attempts} attempts for one booking"
