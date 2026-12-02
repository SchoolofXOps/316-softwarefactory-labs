# Pull request #78: Revert: keep the last workshop list for support

opened 2026-12-02T08:01:29Z, merged 2026-12-02T08:01:37Z, by LOGIN

## Description

The change wrote a file next to the app. The pod's root file system is read-only, so GET /api/workshops answered 500 and the canary was aborted (see the rollout watcher's comment on #75).

## Diff

```diff
diff --git a/app/main.py b/app/main.py
index 342fc64..d05670a 100644
--- a/app/main.py
+++ b/app/main.py
@@ -1,4 +1,3 @@
-import json
 from pathlib import Path
 
 from fastapi import Depends, FastAPI, Header, HTTPException, Request
@@ -12,7 +11,6 @@
 from app.notifications import send_booking_confirmation
 
 templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
-LIST_CACHE = Path(__file__).parent / ".cache" / "workshops.json"
 
 WORKSHOP_SQL = """
 SELECT w.id, w.title, w.starts_on, w.capacity,
@@ -77,11 +75,7 @@ async def metrics():
 
     @app.get("/api/workshops")
     async def list_workshops():
-        rows = await db.fetch_all(WORKSHOP_SQL + " ORDER BY w.id")
-        # Keep the last list next to the app, so the support team can see what visitors saw.
-        LIST_CACHE.parent.mkdir(exist_ok=True)
-        LIST_CACHE.write_text(json.dumps(rows))
-        return rows
+        return await db.fetch_all(WORKSHOP_SQL + " ORDER BY w.id")
 
     # Declared before /api/workshops/{workshop_id}, so the path is not read as an id.
     @app.get("/api/workshops/seats-left")
diff --git a/tests/test_workshop_cache.py b/tests/test_workshop_cache.py
deleted file mode 100644
index aad0567..0000000
--- a/tests/test_workshop_cache.py
+++ /dev/null
@@ -1,9 +0,0 @@
-import json
-
-from app.main import LIST_CACHE
-
-
-async def test_the_last_workshop_list_is_kept_for_support(client):
-    r = await client.get("/api/workshops")
-    assert r.status_code == 200
-    assert json.loads(LIST_CACHE.read_text()) == r.json()
```
