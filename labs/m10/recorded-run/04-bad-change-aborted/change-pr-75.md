# Pull request #75: Keep the last workshop list for support

opened 2026-12-02T07:53:42Z, merged 2026-12-02T07:53:50Z, by LOGIN

## Description

Module 10 prepared change. Every test passes on a laptop. Merging it builds a new image; its canary is expected to fail the success-rate analysis in the cluster.

## Diff

```diff
diff --git a/app/main.py b/app/main.py
index d05670a..342fc64 100644
--- a/app/main.py
+++ b/app/main.py
@@ -1,3 +1,4 @@
+import json
 from pathlib import Path
 
 from fastapi import Depends, FastAPI, Header, HTTPException, Request
@@ -11,6 +12,7 @@
 from app.notifications import send_booking_confirmation
 
 templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
+LIST_CACHE = Path(__file__).parent / ".cache" / "workshops.json"
 
 WORKSHOP_SQL = """
 SELECT w.id, w.title, w.starts_on, w.capacity,
@@ -75,7 +77,11 @@ async def metrics():
 
     @app.get("/api/workshops")
     async def list_workshops():
-        return await db.fetch_all(WORKSHOP_SQL + " ORDER BY w.id")
+        rows = await db.fetch_all(WORKSHOP_SQL + " ORDER BY w.id")
+        # Keep the last list next to the app, so the support team can see what visitors saw.
+        LIST_CACHE.parent.mkdir(exist_ok=True)
+        LIST_CACHE.write_text(json.dumps(rows))
+        return rows
 
     # Declared before /api/workshops/{workshop_id}, so the path is not read as an id.
     @app.get("/api/workshops/seats-left")
diff --git a/tests/test_workshop_cache.py b/tests/test_workshop_cache.py
new file mode 100644
index 0000000..aad0567
--- /dev/null
+++ b/tests/test_workshop_cache.py
@@ -0,0 +1,9 @@
+import json
+
+from app.main import LIST_CACHE
+
+
+async def test_the_last_workshop_list_is_kept_for_support(client):
+    r = await client.get("/api/workshops")
+    assert r.status_code == 200
+    assert json.loads(LIST_CACHE.read_text()) == r.json()
```
