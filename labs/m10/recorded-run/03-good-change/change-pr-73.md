# Pull request #73: Seats left across all workshops (GET /api/workshops/seats-left)

opened 2026-12-02T07:46:14Z, merged 2026-12-02T07:46:21Z, by LOGIN

## Description

Module 10 good change: implements the seats-left ticket. Read-only route, four new tests. Merging it builds a new image (deliver.yml); the deploy pull request then rolls it out as a canary.

## Diff

```diff
diff --git a/app/main.py b/app/main.py
index 355fbe2..d05670a 100644
--- a/app/main.py
+++ b/app/main.py
@@ -77,6 +77,12 @@ async def metrics():
     async def list_workshops():
         return await db.fetch_all(WORKSHOP_SQL + " ORDER BY w.id")
 
+    # Declared before /api/workshops/{workshop_id}, so the path is not read as an id.
+    @app.get("/api/workshops/seats-left")
+    async def seats_left():
+        rows = await db.fetch_all(WORKSHOP_SQL)
+        return {"seats_left": sum(row["seats_remaining"] for row in rows)}
+
     @app.get("/api/workshops/{workshop_id}")
     async def get_workshop(workshop_id: int):
         workshop = await db.fetch_one(WORKSHOP_SQL + " WHERE w.id = ?", workshop_id)
diff --git a/tests/test_seats_left.py b/tests/test_seats_left.py
new file mode 100644
index 0000000..9aa8061
--- /dev/null
+++ b/tests/test_seats_left.py
@@ -0,0 +1,24 @@
+async def test_seats_left_is_the_sum_of_remaining_seats(client):
+    workshops = (await client.get("/api/workshops")).json()
+    r = await client.get("/api/workshops/seats-left")
+    assert r.status_code == 200
+    assert r.json() == {"seats_left": sum(w["capacity"] for w in workshops)}
+
+
+async def test_a_booking_lowers_seats_left_by_one(client):
+    before = (await client.get("/api/workshops/seats-left")).json()["seats_left"]
+    booked = await client.post("/api/workshops/1/bookings", headers={"X-User": "alice"})
+    assert booked.status_code == 201
+    after = (await client.get("/api/workshops/seats-left")).json()["seats_left"]
+    assert after == before - 1
+
+
+async def test_no_workshops_means_zero(app, client):
+    await app.state.db.execute("DELETE FROM workshops")
+    r = await client.get("/api/workshops/seats-left")
+    assert r.json() == {"seats_left": 0}
+
+
+async def test_a_workshop_by_id_still_works(client):
+    r = await client.get("/api/workshops/2")
+    assert r.status_code == 200 and r.json()["id"] == 2
```
