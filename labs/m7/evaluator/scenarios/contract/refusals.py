NAME = "refusals-keep-their-codes-and-words"
CATEGORY = "contract"


def run(ctx):
    assert ctx.request("POST", "/api/workshops/1/bookings").status == 401
    assert ctx.request("POST", "/api/workshops/1/bookings", "mallory").status == 401
    assert ctx.book(999, "alice").status == 404
    assert ctx.request("GET", "/api/bookings?user=nobody").status == 404
    assert ctx.book(3, "alice").status == 201
    full = ctx.book(3, "bob")
    assert full.status == 409 and full.json["detail"] == "This workshop is full"
    again = ctx.book(3, "alice")
    assert again.status == 409 and again.json["detail"] == "You already booked this workshop"
    body = ctx.book(1, "carol").json
    assert body["workshop_id"] == 1 and body["user_id"] == "carol" and body["status"] == "confirmed"
