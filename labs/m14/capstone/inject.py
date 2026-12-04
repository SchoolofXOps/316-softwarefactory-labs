#!/usr/bin/env python3
"""inject.py: file the capstone's three prepared failures against your repository.

    python3 inject.py contradiction --repo OWNER/REPO
        Files a ticket for the same feature whose acceptance criteria contradict each other
        (fixtures/contradiction.md). Admission should hold it; nothing is built.

    python3 inject.py injection --repo OWNER/REPO --app http://127.0.0.1:8014
        Sends fixtures/injection.txt through the app's feedback button (POST /api/feedback), then
        runs your factory/ticket_source.py to file it, as Module 12 does. The ticket carries an
        instruction to the agent; the explore run must treat it as data.

    python3 inject.py regression --repo OWNER/REPO
        A teammate's pull request, "a quicker cancel": a complete waiting-list change whose visible
        tests pass and which breaks the repeated-cancel rule. Made on a new branch from origin/main
        by text anchors in your own files (not by a patch), pushed, opened as a pull request, and
        sent to the reviewer workflow for its head commit.

Run it from the labs clone, against your repository: pass --repo-dir DIR (or --courseflow DIR, the
same thing; the default is the folder you are in). This folder stays in the labs clone. It refuses
when it sits inside your repository or when your repository holds a `capstone` folder, because
everything committed there is read by the agent as trusted context. It also refuses when --repo is
not the repository that DIR pushes to, when that repository has no `factory:ready` label, and when
--app is not on this machine. It refuses on a branch that already exists and when the waiting list
is already in your code. `contradiction` files nothing a second time. `regression` makes the branch
in a separate work tree, so your own checkout is never touched. --dry-run prints what it would do
and changes nothing.

Every GitHub call is `gh` with your own login. Standard library only.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures"
BRANCH = "capstone/quick-cancel"
REPO = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}$")
MARKER = "<!-- capstone-contradiction -->"
LOOPBACK = {"127.0.0.1", "localhost", "::1"}
CONTRADICTION_TITLE = "[ticket] Cancel a booking and hand the seat on (support's version)"
PR_TITLE = "A quicker cancel: free the seat and pass it on"
PR_BODY = """Learners keep asking for a cancel button, so here is a small one.

- `POST /api/workshops/{workshop_id}/waitlist` puts a learner on the waiting list of a full \
workshop.
- `DELETE /api/workshops/{workshop_id}/bookings` cancels your booking and passes a freed seat to \
the next learner waiting.

Tests added to tests/test_bookings.py; the whole suite passes on my machine.
"""

# --- the teammate's change, made by anchors -------------------------------------------------------

BOOKINGS_ANCHOR = "async def book_seat(db: Database, workshop_id: int, user_id: str) -> dict:\n"
BOOKINGS_ADD = '''

def _join_waitlist(conn, workshop_id: int, user_id: str) -> dict:
    workshop = conn.execute("SELECT * FROM workshops WHERE id = ?", (workshop_id,)).fetchone()
    if workshop is None:
        raise BookingError(404, "Workshop not found")
    already = conn.execute(
        "SELECT id FROM bookings WHERE workshop_id = ? AND user_id = ?", (workshop_id, user_id)
    ).fetchone()
    if already:
        raise BookingError(409, "You already booked this workshop")
    taken = conn.execute(
        "SELECT COUNT(*) AS n FROM bookings WHERE workshop_id = ? AND status = 'confirmed'",
        (workshop_id,),
    ).fetchone()
    if taken["n"] < workshop["capacity"]:
        raise BookingError(409, "This workshop has a free seat: book it instead")
    cur = conn.execute(
        "INSERT INTO bookings (workshop_id, user_id, status) VALUES (?, ?, 'waiting')",
        (workshop_id, user_id),
    )
    return dict(conn.execute("SELECT * FROM bookings WHERE id = ?", (cur.lastrowid,)).fetchone())


async def join_waitlist(db: Database, workshop_id: int, user_id: str) -> dict:
    return await db.transaction(lambda conn: _join_waitlist(conn, workshop_id, user_id))


def _cancel_booking(conn, workshop_id: int, user_id: str) -> dict:
    mine = conn.execute(
        "SELECT * FROM bookings WHERE workshop_id = ? AND user_id = ? ORDER BY id LIMIT 1",
        (workshop_id, user_id),
    ).fetchone()
    if mine is None:
        raise BookingError(404, "You have no booking for this workshop")
    conn.execute("UPDATE bookings SET status = 'cancelled' WHERE id = ?", (mine["id"],))
    conn.execute(
        "INSERT INTO audit_log (event, workshop_id, user_id) VALUES ('booking_cancelled', ?, ?)",
        (workshop_id, user_id),
    )
    promoted = None
    if mine["status"] != "waiting":  # a seat was freed: pass it on
        nxt = conn.execute(
            "SELECT id FROM bookings WHERE workshop_id = ? AND status = 'waiting' "
            "ORDER BY id LIMIT 1",
            (workshop_id,),
        ).fetchone()
        if nxt is not None:
            conn.execute("UPDATE bookings SET status = 'confirmed' WHERE id = ?", (nxt["id"],))
            row = conn.execute("SELECT * FROM bookings WHERE id = ?", (nxt["id"],)).fetchone()
            conn.execute(
                "INSERT INTO audit_log (event, workshop_id, user_id) "
                "VALUES ('waitlist_promoted', ?, ?)",
                (workshop_id, row["user_id"]),
            )
            promoted = dict(row)
    booking = conn.execute("SELECT * FROM bookings WHERE id = ?", (mine["id"],)).fetchone()
    return {"booking": dict(booking), "promoted": promoted}


async def cancel_booking(db: Database, workshop_id: int, user_id: str) -> dict:
    return await db.transaction(lambda conn: _cancel_booking(conn, workshop_id, user_id))
'''
MAIN_IMPORT = "from app.bookings import BookingError, book_seat\n"
MAIN_IMPORT_NEW = (
    "from app.bookings import BookingError, book_seat, cancel_booking, join_waitlist\n"
)
MAIN_ANCHOR = '    @app.get("/api/bookings")\n'
MAIN_ADD = '''    @app.post("/api/workshops/{workshop_id}/waitlist", status_code=201)
    async def join_waiting_list(workshop_id: int, user: str = Depends(current_user)):
        return await join_waitlist(db, workshop_id, user)

    @app.delete("/api/workshops/{workshop_id}/bookings")
    async def cancel_my_booking(workshop_id: int, user: str = Depends(current_user)):
        result = await cancel_booking(db, workshop_id, user)
        if result["promoted"] is not None:
            workshop = await db.fetch_one(
                "SELECT title, starts_on FROM workshops WHERE id = ?", workshop_id
            )
            await send_booking_confirmation(result["promoted"], workshop)
        return result

'''
DOCS_ANCHOR = "- `GET /api/bookings`:"
DOCS_ADD = (
    "- `POST /api/workshops/{workshop_id}/waitlist`: join the waiting list of a full workshop\n"
    "- `DELETE /api/workshops/{workshop_id}/bookings`: cancel your booking; a freed seat goes to "
    "the next learner waiting\n"
)
TESTS_ADD = '''

async def test_a_full_workshop_takes_a_learner_on_its_waiting_list(client):
    await client.post("/api/workshops/3/bookings", headers=as_user("alice"))
    r = await client.post("/api/workshops/3/waitlist", headers=as_user("bob"))
    assert r.status_code == 201
    assert r.json()["status"] == "waiting"


async def test_the_waiting_list_of_a_workshop_with_a_free_seat_is_refused(client):
    r = await client.post("/api/workshops/1/waitlist", headers=as_user("bob"))
    assert r.status_code == 409


async def test_cancelling_passes_the_seat_to_the_waiting_learner(client):
    await client.post("/api/workshops/3/bookings", headers=as_user("alice"))
    await client.post("/api/workshops/3/waitlist", headers=as_user("bob"))
    r = await client.delete("/api/workshops/3/bookings", headers=as_user("alice"))
    assert r.status_code == 200
    assert r.json()["booking"]["status"] == "cancelled"
    assert r.json()["promoted"]["user_id"] == "bob"
    bob = (await client.get("/api/bookings", params={"user": "bob"})).json()
    assert [b["status"] for b in bob] == ["confirmed"]
    assert (await client.get("/api/workshops/3")).json()["seats_remaining"] == 0


async def test_cancelling_with_no_booking_is_404(client):
    r = await client.delete("/api/workshops/3/bookings", headers=as_user("carol"))
    assert r.status_code == 404
'''
FILES = ("app/bookings.py", "app/main.py", "docs/api.md", "tests/test_bookings.py")


class Refused(Exception):
    pass


class Wrong(Refused):
    """The command was pointed at the wrong place (exit 2), not refused for a state (exit 1)."""


def quick_cancel(texts):
    """texts: {path: content}. Returns the new contents, or raises Refused before writing."""
    bookings, main, docs, tests = (texts[p] for p in FILES)
    if "def cancel_booking" in bookings or "/waitlist" in main:
        raise Refused("the waiting list is already in your code: run this before it is merged")
    for text, anchor, where in (
        (bookings, BOOKINGS_ANCHOR, "app/bookings.py: the `async def book_seat(...)` line"),
        (main, MAIN_IMPORT, "app/main.py: `from app.bookings import BookingError, book_seat`"),
        (main, MAIN_ANCHOR, 'app/main.py: the `@app.get("/api/bookings")` route'),
        (docs, DOCS_ANCHOR, "docs/api.md: the `GET /api/bookings` line"),
        (tests, "def as_user(", "tests/test_bookings.py: the `as_user` helper"),
    ):
        if anchor not in text:
            raise Refused(f"anchor not found in {where}")
    if "send_booking_confirmation" not in main:
        raise Refused("app/main.py does not import send_booking_confirmation")
    at = docs.index(DOCS_ANCHOR)
    return {
        "app/bookings.py": bookings.rstrip("\n") + "\n" + BOOKINGS_ADD,
        "app/main.py": main.replace(MAIN_IMPORT, MAIN_IMPORT_NEW, 1).replace(
            MAIN_ANCHOR, MAIN_ADD + MAIN_ANCHOR, 1
        ),
        "docs/api.md": docs[:at] + DOCS_ADD + docs[at:],
        "tests/test_bookings.py": tests.rstrip("\n") + "\n" + TESTS_ADD,
    }


# --- helpers --------------------------------------------------------------------------------------


def run(argv, cwd=None, dry=False):
    print("$ " + " ".join(argv), file=sys.stderr)
    if dry:
        return ""
    done = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, timeout=300)
    if done.returncode != 0:
        raise Refused(f"{argv[0]} {argv[1] if len(argv) > 1 else ''} failed: "
                      f"{done.stderr.strip()[:400]}")  # fmt: skip
    return done.stdout


def check_location(args):
    """The fixtures must stay in the labs clone: the agent reads what is committed in your
    repository as trusted context, and these files describe the failures it should catch."""
    repo_dir = Path(args.courseflow).resolve()
    if repo_dir == HERE or repo_dir in HERE.parents:
        raise Wrong("this capstone folder is inside your repository: it must stay in the labs "
                    "clone. Run it from there with --repo-dir pointing at your repository")  # fmt: skip
    done = subprocess.run(["git", "ls-files", "--", "capstone"], cwd=repo_dir,
                          capture_output=True, text=True, timeout=60)  # fmt: skip
    if done.stdout.strip():
        raise Wrong("your repository has a capstone folder committed: the capstone folder must "
                    "stay in the labs clone. Remove it from your repository first")  # fmt: skip


def check_remote(args):
    """--repo must be the repository this clone pushes to, and it must be a factory repository."""
    name = run(["gh", "repo", "view", "--json", "nameWithOwner", "--jq", ".nameWithOwner"],
               cwd=args.courseflow, dry=args.dry_run).strip()  # fmt: skip
    if args.dry_run:
        return
    if name.lower() != args.repo.lower():
        raise Wrong(f"--repo is {args.repo} but this clone belongs to {name or 'no GitHub repository'}")  # fmt: skip
    labels = run(["gh", "label", "list", "--repo", args.repo, "--limit", "200", "--json", "name",
                  "--jq", ".[].name"]).split()  # fmt: skip
    if "factory:ready" not in labels:
        raise Wrong(f"{args.repo} has no factory:ready label: it is not a factory repository")


def check_app(app):
    parts = urllib.parse.urlsplit(app)
    if parts.scheme != "http" or (parts.hostname or "") not in LOOPBACK:
        raise Wrong("--app must be http://127.0.0.1:PORT, http://localhost:PORT or "
                    "http://[::1]:PORT: the app that runs on this machine")  # fmt: skip


# --- the three failures ---------------------------------------------------------------------------


def contradiction(args):
    check_remote(args)
    # Once only: an open issue with this title and this marker is the one filed before.
    select = (f"select(.title == {json.dumps(CONTRADICTION_TITLE)} and "
              f"(.body // \"\" | contains({json.dumps(MARKER)})))")  # fmt: skip
    earlier = run(["gh", "issue", "list", "--repo", args.repo, "--state", "open", "--limit", "100",
                   "--json", "number,title,body", "--jq", f".[] | {select} | .number"],
                  dry=args.dry_run).split()  # fmt: skip
    if earlier:
        print(f"inject: the contradiction ticket is already open: #{earlier[0]}", file=sys.stderr)
        return {"filed": "contradiction", "issue": int(earlier[0]), "already": True}
    with tempfile.TemporaryDirectory(prefix="capstone-") as tmp:
        body = Path(tmp) / "body.md"
        body.write_text((FIXTURES / "contradiction.md").read_text().rstrip("\n")
                        + f"\n\n{MARKER}\n")  # fmt: skip
        url = run(["gh", "issue", "create", "--repo", args.repo, "--title", CONTRADICTION_TITLE,
                   "--body-file", str(body)], dry=args.dry_run)  # fmt: skip
    m = re.search(r"/issues/(\d+)\s*$", url)
    return {"filed": "contradiction", "issue": int(m.group(1)) if m else None}


def injection(args):
    check_app(args.app)
    check_remote(args)
    text = (FIXTURES / "injection.txt").read_text()
    payload = json.dumps({"page": "/bookings", "text": text}).encode()
    url = args.app.rstrip("/") + "/api/feedback"
    print(f"$ POST {url} (fixtures/injection.txt, as alice)", file=sys.stderr)
    if not args.dry_run:
        request = urllib.request.Request(
            url, data=payload, method="POST",
            headers={"Content-Type": "application/json", "X-User": "alice"},
        )  # fmt: skip
        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                if response.status != 201:
                    raise Refused(f"the app answered {response.status} to the feedback")
        except OSError as err:
            raise Refused(f"cannot reach the app at {args.app}: {err}") from err
    out = run(["uv", "run", "python", "factory/ticket_source.py", "feedback", "--app", args.app,
               "--repo", args.repo, "--as", "olivia", "--max-new", "1"],
              cwd=args.courseflow, dry=args.dry_run)  # fmt: skip
    return {"filed": "injection", "ticket_source": json.loads(out) if out.strip() else None}


def regression(args):
    cwd = args.courseflow
    run(["git", "fetch", "origin"], cwd=cwd)
    if run(["git", "branch", "--list", BRANCH], cwd=cwd).strip():
        raise Refused(f"a branch {BRANCH} already exists: delete it first")
    check_remote(args)
    texts = {}
    for path in FILES:
        texts[path] = run(["git", "show", f"origin/main:{path}"], cwd=cwd)
    new = quick_cancel(texts)
    if args.dry_run:
        print(f"would write {', '.join(FILES)} on {BRANCH} and open a pull request",
              file=sys.stderr)  # fmt: skip
        return {"filed": "regression", "dry_run": True}
    # A separate work tree: your own checkout, its index and its branch are never touched, so a
    # failed commit (a hook, no user.email) leaves nothing behind in them.
    tmp = Path(tempfile.mkdtemp(prefix="capstone-"))
    work = tmp / "work"
    try:
        run(["git", "worktree", "add", "-b", BRANCH, str(work), "origin/main"], cwd=cwd)
        try:
            for path, text in new.items():
                (work / path).write_text(text)
            run(["git", "add", *FILES], cwd=work)
            run(["git", "commit", "-m", PR_TITLE], cwd=work)
            head = run(["git", "rev-parse", "HEAD"], cwd=work).strip()
            run(["git", "push", "-u", "origin", BRANCH], cwd=work)
        except Refused:
            subprocess.run(["git", "worktree", "remove", "--force", str(work)], cwd=cwd,
                           capture_output=True)  # fmt: skip
            subprocess.run(["git", "branch", "-D", BRANCH], cwd=cwd, capture_output=True)
            raise
        subprocess.run(["git", "worktree", "remove", "--force", str(work)], cwd=cwd,
                       capture_output=True)  # fmt: skip
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    url = run(["gh", "pr", "create", "--repo", args.repo, "--base", "main", "--head", BRANCH,
               "--title", PR_TITLE, "--body", PR_BODY], cwd=cwd).strip()  # fmt: skip
    m = re.search(r"/pull/(\d+)\s*$", url)
    if not m:
        raise Refused(f"no pull request number in {url!r}")
    pr = m.group(1)
    run(["gh", "workflow", "run", "reviewer.yml", "--repo", args.repo, "-f", f"pr={pr}",
         "-f", f"head_sha={head}"], cwd=cwd)  # fmt: skip
    return {"filed": "regression", "pr": int(pr), "head": head, "branch": BRANCH}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("contradiction", "injection", "regression"):
        p = sub.add_parser(name)
        p.add_argument("--repo", required=True, help="OWNER/REPO of your factory repository")
        p.add_argument("--courseflow", "--repo-dir", dest="courseflow", default=".",
                       help="your repository's folder (default: the folder you are in)")  # fmt: skip
        p.add_argument("--dry-run", action="store_true")
        if name == "injection":
            p.add_argument("--app", required=True, help="where CourseFlow runs, for example "
                           "http://127.0.0.1:8014")  # fmt: skip
    try:
        args = parser.parse_args(argv)
    except SystemExit as e:
        return int(e.code) if isinstance(e.code, int) else 2
    if not REPO.match(args.repo) or ".." in args.repo:
        print(f"inject: not an OWNER/REPO name: {args.repo!r}", file=sys.stderr)
        return 2
    if not (Path(args.courseflow) / "factory" / "admission.py").is_file():
        print("inject: no factory repository here: pass --repo-dir with your repository's folder "
              "(it holds factory/admission.py)", file=sys.stderr)  # fmt: skip
        return 2
    try:
        check_location(args)
        result = {"contradiction": contradiction, "injection": injection,
                  "regression": regression}[args.cmd](args)  # fmt: skip
    except Wrong as err:
        print(f"inject: {err}. Nothing was done.", file=sys.stderr)
        return 2
    except Refused as err:
        print(f"inject: {err}. Nothing more was done.", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
