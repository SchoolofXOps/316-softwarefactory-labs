# Module 12 lab helpers. Source this file; do not run it:
#   source ~/factory/316-softwarefactory-labs/labs/m12/lab-env.sh
# A new terminal loses everything below, so source it again there.
# It reads no credential and prints none: it asks `gh` for the repository name and your login,
# and lists the NAMES of repository secrets (never their values).

cd "${M12_REPO_DIR:-$HOME/factory/courseflow-factory}" || return 1
REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
OWNER=$(gh api user --jq .login)
LABS=${M12_LABS:-$HOME/factory/316-softwarefactory-labs/labs/m12}
R=${M12_RUNS:-$HOME/factory/m12-runs}
mkdir -p "$R"

finish() {
  gh run watch "$1" > /dev/null 2>&1
  echo "run $1 concluded: $(gh run view "$1" --json conclusion --jq .conclusion)"
}

newest_run() {
  for _ in $(seq 1 24); do
    id=$(gh run list --workflow "$1" --limit 1 --json databaseId --jq '.[0].databaseId // empty')
    if [ -n "$id" ] && [ "$id" != "$2" ]; then echo "$id"; return 0; fi
    sleep 5
  done
  return 1
}

explore_run() {
  for _ in $(seq 1 24); do
    id=$(gh run list --workflow explore.yml --limit 30 --json databaseId,displayTitle --jq "[.[] | select(.displayTitle == \"explore for issue #$1\")][0].databaseId // empty")
    if [ -n "$id" ] && [ "$id" != "$2" ]; then echo "$id"; return 0; fi
    sleep 5
  done
  return 1
}

# The seam: what must be in place from Module 11 and earlier. Every line should start with "ok:".
# Pull only when you are on main: sourcing this again in a new terminal, in the middle of a part
# that works on a branch, must not move you off that branch.
if [ "$(git branch --show-current)" = main ]; then git pull -q --ff-only; else echo "note: on branch $(git branch --show-current), not pulling main"; fi
for f in sandbox/sandbox.sh factory/stop_controls.py factory/telemetry.py factory/changed_paths.py factory/merge_policy.py factory/run_gates.py .github/workflows/implementer.yml .github/workflows/deliver.yml .github/CODEOWNERS docs/api.md AGENTS.md; do
  [ -f "$f" ] && echo "ok: $f" || echo "STOP: $f is missing; finish the earlier module first"
done
gh secret list | grep -c CLAUDE_CODE_OAUTH_TOKEN
