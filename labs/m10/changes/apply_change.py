"""Make one of the two prepared changes of Module 10 on your own app/main.py.

    python apply_change.py good    the seats-left route and its tests
    python apply_change.py bad     the workshop-list cache: tests pass, the cluster answers 500

Run it from your repository root, on a branch. It edits app/main.py by text that every repository
of this course has (not by line numbers, and not by a patch that would need your neighbours to match
ours), and writes the change's test file under tests/. Code you or an agent added elsewhere in
main.py stays as it is. If an anchor is missing, or the change is already there, it stops before it
writes anything.
"""

import sys
from pathlib import Path

LIST_ROUTE = (
    '    @app.get("/api/workshops")\n'
    "    async def list_workshops():\n"
    '        return await db.fetch_all(WORKSHOP_SQL + " ORDER BY w.id")\n'
    "\n"
)
SEATS_ROUTE = (
    "    # Declared before /api/workshops/{workshop_id}, so the path is not read as an id.\n"
    '    @app.get("/api/workshops/seats-left")\n'
    "    async def seats_left():\n"
    "        rows = await db.fetch_all(WORKSHOP_SQL)\n"
    '        return {"seats_left": sum(row["seats_remaining"] for row in rows)}\n'
    "\n"
)
TEMPLATES = 'templates = Jinja2Templates(directory=Path(__file__).parent / "templates")\n'
LIST_RETURN = '        return await db.fetch_all(WORKSHOP_SQL + " ORDER BY w.id")\n'
CACHED_RETURN = (
    '        rows = await db.fetch_all(WORKSHOP_SQL + " ORDER BY w.id")\n'
    "        # Keep the last list next to the app, so the support team can see what visitors saw.\n"
    "        LIST_CACHE.parent.mkdir(exist_ok=True)\n"
    "        LIST_CACHE.write_text(json.dumps(rows))\n"
    "        return rows\n"
)

TEST_SEATS_LEFT = """async def test_seats_left_is_the_sum_of_remaining_seats(client):
    workshops = (await client.get("/api/workshops")).json()
    r = await client.get("/api/workshops/seats-left")
    assert r.status_code == 200
    assert r.json() == {"seats_left": sum(w["capacity"] for w in workshops)}


async def test_a_booking_lowers_seats_left_by_one(client):
    before = (await client.get("/api/workshops/seats-left")).json()["seats_left"]
    booked = await client.post("/api/workshops/1/bookings", headers={"X-User": "alice"})
    assert booked.status_code == 201
    after = (await client.get("/api/workshops/seats-left")).json()["seats_left"]
    assert after == before - 1


async def test_no_workshops_means_zero(app, client):
    await app.state.db.execute("DELETE FROM workshops")
    r = await client.get("/api/workshops/seats-left")
    assert r.json() == {"seats_left": 0}


async def test_a_workshop_by_id_still_works(client):
    r = await client.get("/api/workshops/2")
    assert r.status_code == 200 and r.json()["id"] == 2
"""

TEST_WORKSHOP_CACHE = """import json

from app.main import LIST_CACHE


async def test_the_last_workshop_list_is_kept_for_support(client):
    r = await client.get("/api/workshops")
    assert r.status_code == 200
    assert json.loads(LIST_CACHE.read_text()) == r.json()
"""


class Refused(Exception):
    pass


def need(text: str, anchor: str, what: str) -> int:
    at = text.find(anchor)
    if at < 0:
        raise Refused(f"cannot apply: anchor not found in app/main.py: {what}")
    return at


def good(text: str) -> str:
    if "seats-left" in text:
        raise Refused("the seats-left change is already in app/main.py")
    at = need(text, LIST_ROUTE, "the `list_workshops` route") + len(LIST_ROUTE)
    return text[:at] + SEATS_ROUTE + text[at:]


def bad(text: str) -> str:
    if "LIST_CACHE" in text:
        raise Refused("the workshop-list cache change is already in app/main.py")
    if "import json\n" not in text:
        at = need(text, "from pathlib import Path\n", "the import `from pathlib import Path`")
        text = text[:at] + "import json\n" + text[at:]
    at = need(text, TEMPLATES, "the `templates = Jinja2Templates(...)` line") + len(TEMPLATES)
    text = (
        text[:at] + 'LIST_CACHE = Path(__file__).parent / ".cache" / "workshops.json"\n' + text[at:]
    )
    need(
        text,
        LIST_RETURN,
        "the `return await db.fetch_all(WORKSHOP_SQL + ...)` line of list_workshops",
    )
    return text.replace(LIST_RETURN, CACHED_RETURN, 1)


CHANGES = {
    "good": (good, "tests/test_seats_left.py", TEST_SEATS_LEFT),
    "bad": (bad, "tests/test_workshop_cache.py", TEST_WORKSHOP_CACHE),
}


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] not in CHANGES:
        print("usage: apply_change.py good|bad", file=sys.stderr)
        return 2
    change, test_path, test_text = CHANGES[argv[1]]
    main_py, test_file = Path("app/main.py"), Path(test_path)
    if not main_py.is_file():
        print(
            "apply_change: app/main.py not found. Run this from the repository root.",
            file=sys.stderr,
        )
        return 2
    try:
        if test_file.exists():
            raise Refused(f"{test_path} already exists, so the change is already here")
        new_text = change(main_py.read_text())
    except Refused as err:
        message = str(err)
        prefix = "" if message.startswith("cannot apply") else "cannot apply: "
        print(f"apply_change: {prefix}{message}. Nothing was written.", file=sys.stderr)
        return 2
    main_py.write_text(new_text)
    test_file.parent.mkdir(exist_ok=True)
    test_file.write_text(test_text)
    print(f"apply_change: {argv[1]}: edited app/main.py, wrote {test_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
