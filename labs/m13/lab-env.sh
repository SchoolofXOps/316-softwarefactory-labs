# Module 13 lab helpers. Source this file; do not run it:
#   source ~/factory/316-softwarefactory-labs/labs/m13/lab-env.sh
# A new terminal loses everything below, so source it again there.
# It reads no credential and prints none: it asks `gh` for the repository name, your login and the
# first two lines of `gh auth status` (the account name, never a token).
#
# Paths can be overridden before you source it:
#   M13_REPO_DIR  your clone of the repository  (default ~/factory/courseflow-factory)
#   M13_LABS      the Module 13 labs folder     (default ~/factory/316-softwarefactory-labs/labs/m13)
#   M13_RUNS      a scratch folder for this lab (default ~/factory/m13-runs)

cd "${M13_REPO_DIR:-$HOME/factory/courseflow-factory}" || return 1
REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
OWNER=$(gh api user --jq .login)
LABS=${M13_LABS:-$HOME/factory/316-softwarefactory-labs/labs/m13}
R=${M13_RUNS:-$HOME/factory/m13-runs}
mkdir -p "$R"

# Wait for a run to end, then say how it ended.
finish() {
  gh run watch "$1" > /dev/null 2>&1
  echo "run $1 concluded: $(gh run view "$1" --json conclusion --jq .conclusion)"
}

# The id of a run of workflow $1 that is not $2 (the newest one you saw before you started it).
newest_run() {
  for _ in $(seq 1 24); do
    id=$(gh run list --workflow "$1" --limit 1 --json databaseId --jq '.[0].databaseId // empty')
    if [ -n "$id" ] && [ "$id" != "$2" ]; then echo "$id"; return 0; fi
    sleep 5
  done
  return 1
}

# Start the dependency workflow with the given -f options, and wait for it.
run_dep() {
  prev=$(gh run list --workflow dependency-update.yml --limit 1 --json databaseId --jq '.[0].databaseId // empty')
  gh workflow run dependency-update.yml "$@"
  id=$(newest_run dependency-update.yml "$prev") && finish "$id"
}

# The newest pull request from branch $1, open or not.
pr_of() {
  gh pr list --state all --head "$1" --json number --jq '.[0].number // empty'
}

# What the merge policy said on pull request $1.
policy_of() {
  gh pr view "$1" --json comments --jq '[.comments[].body | select(contains("Merge policy:"))] | last' | grep -E 'Merge policy:|note:'
}

# The level the factory would use now for dependency-update at tier low: the file on main, the code
# owners and every demotion record, read the way the factory reads them.
level_now() {
  git fetch -q origin
  T=$(mktemp -d)
  git show origin/main:factory/autonomy.yaml > "$T/a.yaml"
  uv run python -I factory/autonomy_events.py collect --repo "$REPO" --branch main --out "$T/live.json" > /dev/null
  uv run python -I factory/autonomy.py level --file "$T/a.yaml" --live "$T/live.json" --class dependency-update --tier low | jq -c '{granted, effective, notes}'
  rm -rf "${T:?}"
}

# The seam: what must be in place from Module 12 and earlier. Every line should start with "ok:".
# Pull only when you are on main: sourcing this again in a new terminal, in the middle of a part
# that works on a branch, must not move you off that branch.
if [ "$(git branch --show-current)" = main ]; then git pull -q --ff-only; else echo "note: on branch $(git branch --show-current), not pulling main"; fi
for f in factory/merge_policy.py factory/run_gates.py factory/protected_paths.py factory/changed_paths.py factory/permissions_check.py factory/supply_chain_check.py factory/typecheck.py .github/workflows/retro.yml .github/workflows/deliver.yml .github/CODEOWNERS uv.lock; do
  [ -f "$f" ] && echo "ok: $f" || echo "STOP: $f is missing; finish the earlier module first"
done
gh auth status 2>&1 | head -n 2
