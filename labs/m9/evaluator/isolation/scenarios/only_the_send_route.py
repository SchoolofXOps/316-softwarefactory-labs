NAME = "through the relay the candidate can only send a message to the twin, never control it"
CATEGORY = "isolation"


def run(ctx):
    ctx.request("POST", "/send")
    assert len(ctx.twin.sent) == 1
    ctx.twin.faults(rate_limit_max=7)
    answers = ctx.request("GET", "/twin-routes").json
    assert len(answers) == 7
    allowed = [route for route, code in answers.items() if code not in (404, 405, 501)]
    assert not allowed, f"{len(allowed)} other route(s) answered"
    assert len(ctx.twin.sent) == 1, "the candidate changed what the twin recorded"
