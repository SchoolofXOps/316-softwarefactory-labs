NAME = "the candidate reaches the email twin through the relay and the runner sees the message"
CATEGORY = "isolation"
EMAIL = True


def run(ctx):
    reply = ctx.request("POST", "/send").json
    assert reply["sent"] is True, reply
    assert len(ctx.twin.sent) == 1
