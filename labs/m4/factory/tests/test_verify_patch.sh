#!/usr/bin/env bash
# test_verify_patch.sh — verify-patch.sh must leave the repository exactly as it
# found it: same branch, no verify-* branch, no file from the patch, and every
# untracked file of the learner (a worksheet, a ticket) still there.
#
#   bash factory/tests/test_verify_patch.sh <patch-file>
#
# Run from the repository root. Uses the real tests, so it takes a few seconds.
# The checks are strings evaluated later on purpose.
# shellcheck disable=SC2016,SC2034
set -u
patch="${1:?usage: test_verify_patch.sh <patch-file>}"
patch="$(cd "$(dirname "$patch")" && pwd)/$(basename "$patch")"
fail=0
check() { if eval "$2"; then echo "PASS: $1"; else echo "FAIL: $1"; fail=$((fail + 1)); fi; }

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
git clone -q . "$work/repo" || exit 2
cp factory/verify-patch.sh "$work/repo/factory/verify-patch.sh"
[ -f factory/check_last_seat_rules.py ] && cp factory/check_last_seat_rules.py "$work/repo/factory/"
cd "$work/repo" || exit 2
git add -A && git -c user.name=t -c user.email=t@t commit -q -m "test baseline" >/dev/null 2>&1

echo "my answers" > worksheet-mine.md              # untracked, at the root
mkdir -p factory/tickets && echo "a ticket" > factory/tickets/mine.md   # untracked, nested
start="$(git rev-parse --abbrev-ref HEAD)"

bash factory/verify-patch.sh "$patch" "$work/out" >/dev/null 2>&1

check "untracked file at the root survives"      '[ "$(cat worksheet-mine.md 2>/dev/null)" = "my answers" ]'
check "untracked nested file survives"           '[ "$(cat factory/tickets/mine.md 2>/dev/null)" = "a ticket" ]'
check "back on the starting branch"              '[ "$(git rev-parse --abbrev-ref HEAD)" = "$start" ]'
check "no verify-* branch left"                  '[ -z "$(git branch --list "verify-*")" ]'
check "tracked files are unchanged"              '[ -z "$(git status --porcelain --untracked-files=no)" ]'
check "files added by the patch are gone"        '[ "$(git status --porcelain | grep -c "^??")" -eq 2 ]'
check "results were written"                     '[ -s "$work/out/tests-after-patch.txt" ]'

echo
echo "$((7 - fail)) passed, $fail failed"
[ "$fail" -eq 0 ]
