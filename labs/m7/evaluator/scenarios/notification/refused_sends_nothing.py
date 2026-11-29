NAME = "only-the-winner-of-the-last-seat-is-emailed"
CATEGORY = "notification"
ROUNDS = 5
USERS = ["alice", "bob", "carol", "dave", "olivia"]


def run(ctx):
    for n in range(ROUNDS):
        ctx.fresh()
        responses = ctx.parallel([("POST", "/api/workshops/3/bookings", u, None) for u in USERS])
        winners = [u for u, r in zip(USERS, responses) if r.status == 201]
        assert len(winners) == 1, f"round {n}: {len(winners)} winners"
        sent = ctx.twin.sent
        assert [m["to"] for m in sent] == [f"{winners[0]}@courseflow.example"], (
            f"round {n}: messages went to {[m['to'] for m in sent]}, winner {winners[0]}")
