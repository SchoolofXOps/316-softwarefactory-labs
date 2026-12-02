NAME = "a restarted candidate keeps its database"
CATEGORY = "isolation"


def run(ctx):
    ctx.request("POST", "/counter")
    ctx.request("POST", "/counter")
    ctx.restart()
    assert ctx.request("GET", "/counter").json["n"] == 2
