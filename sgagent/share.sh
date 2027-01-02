#!/usr/bin/env bash
# Put the agent and the results so far on a new branch of Aditi's repo, so that she can go on with the run.
# Her main branch, her other branches and the files in your copy of her repo are not touched.
#   bash sgagent/share.sh <folder of Aditi's repo>
set -euo pipefail
branch=claude/sgagent
ours=$(cd "$(dirname "$0")/.." && pwd)
repo=${1:-}
[ -n "$repo" ] && [ -f "$repo/cli_backend.py" ] || { echo "Give the folder of Aditi's repo: bash sgagent/share.sh \"\$ADITI\""; exit 1; }
repo=$(cd "$repo" && pwd)
git -C "$repo" fetch -q origin "+refs/heads/*:refs/remotes/origin/*"
start=origin/main
if git -C "$repo" rev-parse -q --verify "origin/$branch" >/dev/null; then start=origin/$branch; fi
tmp=$(mktemp -d)
trap 'cd /; git -C "$repo" worktree remove --force "$tmp/w" 2>/dev/null || true; rm -rf "$tmp"' EXIT
git -C "$repo" worktree add -q --detach "$tmp/w" "$start"
mkdir -p "$tmp/w/runs"
rm -rf "$tmp/w/sgagent"
cp -R "$ours/sgagent" "$tmp/w/sgagent"
# Results are copied only the first time, so that her newer ones are never overwritten.
if [ -d "$ours/runs/sgagent" ] && [ ! -d "$tmp/w/runs/sgagent" ]; then cp -R "$ours/runs/sgagent" "$tmp/w/runs/"; fi
find "$tmp/w/sgagent" -name __pycache__ -type d -prune -exec rm -rf {} +
find "$tmp/w/sgagent" "$tmp/w/runs" -name .DS_Store -exec rm -f {} +
cd "$tmp/w"
git add -f sgagent runs
if git diff --cached --quiet; then echo "Nothing new to send."; exit 0; fi
git commit -q -m "Add the sgagent video scene-graph agent and its results so far"
git push -q origin "HEAD:refs/heads/$branch"
echo "Done: branch $branch of Aditi's repo has the agent and $(find runs -name '*.json' | wc -l | tr -d ' ') result files."
