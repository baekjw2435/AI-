#!/bin/bash
# Mid-run external backup of the latest checkpoints while the solvers keep running (2026-12-06).
# usage: night_backup.sh TAG NOTE DIR [DIR ...]
# For each DIR: copy DIR/state.tt to DIR/snap.tt (a checkpoint is written to .tmp and renamed, so state.tt is always
# a complete file), stage the copies with backup_states.py (FILE=RELPATH), push the session branch, run the upload job,
# download again and compare SHA-256 (gz and unpacked), then remove the staging copy and the snapshots.
set -euo pipefail
TAG=$1; NOTE=$2; shift 2
ARGS=()
for D in "$@"; do
  cp "$D/state.tt" "$D/snap.tt"
  ARGS+=("$D/snap.tt=${D#/home/user/AI-/.work/}/state.tt")
done
cd /home/user/AI-/basic_root/alt_first_moves
python3 backup_states.py stage "$TAG" /home/user/AI-/.work/session_wt/release_staging "$NOTE" "${ARGS[@]}"
cd /home/user/AI-/.work/session_wt
git add "release_staging/$TAG"
git commit -q -m "릴리스 대기 파일 보관: $TAG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XVeXLCnT4dbaeRh35b2uqX"
for i in 1 2 3 4; do git push -q origin ccr-e9c317a6-opqe7c && break; sleep $((2**i)); done
gh api -X POST repos/baekjw2435/AI-/actions/workflows/upload-proof-releases.yml/dispatches -f ref=ccr-e9c317a6-opqe7c \
  -f "inputs[tags]=$TAG" -f 'inputs[target]=ccr-15ac48c4-91g5f3' -f 'inputs[upload]=yes'
sleep 20
RID=$(gh api "repos/baekjw2435/AI-/actions/workflows/upload-proof-releases.yml/runs?per_page=1&event=workflow_dispatch" --jq '.workflow_runs[0].id')
until [ "$(gh api repos/baekjw2435/AI-/actions/runs/$RID --jq .status)" = completed ]; do sleep 15; done
echo "upload run $RID: $(gh api repos/baekjw2435/AI-/actions/runs/$RID --jq .conclusion)"
cd /home/user/AI-/basic_root/alt_first_moves
python3 backup_states.py check "$TAG"
cd /home/user/AI-/.work/session_wt
git rm -rq "release_staging/$TAG"
git commit -q -m "확인 끝난 $TAG 대기 사본 정리(릴리스에 그대로 있음)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XVeXLCnT4dbaeRh35b2uqX"
for i in 1 2 3 4; do git push -q origin ccr-e9c317a6-opqe7c && break; sleep $((2**i)); done
for D in "$@"; do rm -f "$D/snap.tt"; done
echo "backup done: $TAG"
