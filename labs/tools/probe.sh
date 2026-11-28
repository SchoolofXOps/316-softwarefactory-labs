#!/usr/bin/env bash
# probe.sh — check that the tools this course needs are installed.
#
#   bash labs/tools/probe.sh            # tools for Modules 1 to 9 and 12 to 14 (jq is used from Module 3)
#   bash labs/tools/probe.sh --cluster  # also the cluster tools for Modules 10 and 11
#
# Exit code 0 means every required tool answered. Any other exit code means at
# least one is missing; the lines marked MISSING say which.

set -u

want_cluster=0
[ "${1:-}" = "--cluster" ] && want_cluster=1

missing=0

# check NAME COMMAND...  — run COMMAND, print its first line, or mark the tool missing.
check() {
  local name="$1"
  shift
  local out
  if ! command -v "$1" >/dev/null 2>&1; then
    printf '%-8s MISSING  (%s not found on PATH)\n' "$name" "$1"
    missing=$((missing + 1))
    return
  fi
  if out="$("$@" 2>&1)"; then
    printf '%-8s ok       %s\n' "$name" "$(printf '%s\n' "$out" | head -n 1)"
  else
    printf '%-8s MISSING  (%s failed: %s)\n' "$name" "$*" "$(printf '%s\n' "$out" | head -n 1)"
    missing=$((missing + 1))
  fi
}

check git    git --version
check gh     gh --version
check docker docker version --format '{{.Server.Version}}'
check claude claude --version
check uv     uv --version
check jq     jq --version

if [ "$want_cluster" -eq 1 ]; then
  check kind    kind --version
  check kubectl kubectl version --client
fi

if [ "$missing" -gt 0 ]; then
  printf '\n%d tool(s) missing. See the setup pages on the course site.\n' "$missing"
  exit 1
fi
printf '\nAll required tools found.\n'
