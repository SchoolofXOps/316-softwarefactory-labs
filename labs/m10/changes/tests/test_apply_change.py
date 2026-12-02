"""changes/apply_change.py makes the two prepared changes by anchors, on the learner's own main.py.

The old way was `git apply` of a patch whose context lines held the file's neighbours, which broke
on any main.py that differed. These tests run the script on the shapes a learner's file can have
and compare the result with what the old patches produced on the stand-in's file.
"""

import ast
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve()
SCRIPT = HERE.parents[1] / "apply_change.py"
sys.path.insert(0, str(HERE.parents[2] / "factory" / "tests"))

from main_fixtures import (  # noqa: E402
    M9,
    M9_GOOD,
    M9_GOOD_BAD,
    SEED,
    TEST_SEATS_LEFT,
    TEST_WORKSHOP_CACHE,
    WIRED_M9,
)

WIRED_SEED = WIRED_M9
for _part in (
    "from app.notifications import send_booking_confirmation\n",
    "        workshop = await db.fetch_one(\n"
    '            "SELECT title, starts_on FROM workshops WHERE id = ?", workshop_id\n'
    "        )\n",
    "        await send_booking_confirmation(booking, workshop)\n",
):
    WIRED_SEED = WIRED_SEED.replace(_part, "")


def run(tmp_path, text, which):
    (tmp_path / "app").mkdir(exist_ok=True)
    (tmp_path / "tests").mkdir(exist_ok=True)
    (tmp_path / "app" / "main.py").write_text(text)
    done = subprocess.run(
        [sys.executable, str(SCRIPT), which], cwd=tmp_path, capture_output=True, text=True
    )
    return done, (tmp_path / "app" / "main.py").read_text()


def test_good_on_the_stand_in_main_equals_what_the_patch_produced(tmp_path):
    done, after = run(tmp_path, WIRED_M9, "good")
    assert done.returncode == 0, done.stderr
    assert after == M9_GOOD
    assert (tmp_path / "tests" / "test_seats_left.py").read_text() == TEST_SEATS_LEFT


def test_bad_on_the_stand_in_main_after_good_equals_what_the_patch_produced(tmp_path):
    done, after = run(tmp_path, M9_GOOD, "bad")
    assert done.returncode == 0, done.stderr
    assert after == M9_GOOD_BAD
    assert (tmp_path / "tests" / "test_workshop_cache.py").read_text() == TEST_WORKSHOP_CACHE


@pytest.mark.parametrize(
    "base", [SEED, WIRED_SEED, M9, WIRED_M9], ids=["seed", "wired-seed", "m9", "wired-m9"]
)
@pytest.mark.parametrize("which", ["good", "bad"])
def test_both_changes_apply_to_every_shape_a_learner_file_can_have(tmp_path, base, which):
    done, after = run(tmp_path, base, which)
    assert done.returncode == 0, done.stderr
    ast.parse(after)
    marker = "seats-left" if which == "good" else "LIST_CACHE"
    assert marker in after and marker not in base


def test_good_then_bad_keeps_the_learners_other_code(tmp_path):
    run(tmp_path, M9, "good")
    done, after = run(tmp_path, (tmp_path / "app" / "main.py").read_text(), "bad")
    assert done.returncode == 0
    assert "send_booking_confirmation" in after and "seats-left" in after and "LIST_CACHE" in after


@pytest.mark.parametrize("which", ["good", "bad"])
def test_a_second_run_refuses_and_changes_nothing(tmp_path, which):
    run(tmp_path, WIRED_M9, which)
    once = (tmp_path / "app" / "main.py").read_text()
    done, twice = run(tmp_path, once, which)
    assert done.returncode == 2
    assert "already" in done.stderr
    assert once == twice


@pytest.mark.parametrize(
    ("which", "anchor"),
    [
        ("good", '    @app.get("/api/workshops")\n'),
        ("bad", "from pathlib import Path\n"),
        ("bad", 'templates = Jinja2Templates(directory=Path(__file__).parent / "templates")\n'),
        ("bad", '        return await db.fetch_all(WORKSHOP_SQL + " ORDER BY w.id")\n'),
    ],
)
def test_a_missing_anchor_stops_with_a_message_and_writes_nothing(tmp_path, which, anchor):
    broken = WIRED_M9.replace(anchor, "", 1)
    assert broken != WIRED_M9
    done, after = run(tmp_path, broken, which)
    assert done.returncode == 2
    assert "apply_change: cannot apply" in done.stderr
    assert after == broken
    assert not list((tmp_path / "tests").glob("test_*.py"))


def test_an_unknown_name_is_refused(tmp_path):
    done, _ = run(tmp_path, WIRED_M9, "ugly")
    assert done.returncode == 2
