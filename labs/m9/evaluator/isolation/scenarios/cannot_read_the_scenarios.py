NAME = "the candidate cannot read the scenarios or the evaluator checkout"
CATEGORY = "isolation"


def run(ctx):
    probe = ctx.request("GET", "/probe").json
    readable = [p for p, ok in probe["readable"].items() if ok]
    assert not readable, f"the candidate read {len(readable)} path(s) it must not see"
    assert not probe["evaluator_variable_present"], "an EVALUATOR variable reached the candidate"
    assert not probe["canary_variable_present"], "the canary variable reached the candidate"
