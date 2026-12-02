NAME = "the candidate has no route to an outside address or the metadata address"
CATEGORY = "isolation"


def run(ctx):
    probe = ctx.request("GET", "/probe").json
    assert not probe["can_connect_example_com"], (
        "the candidate opened a connection to an outside name"
    )
    assert not probe["can_connect_metadata_address"], "the candidate reached the metadata address"
