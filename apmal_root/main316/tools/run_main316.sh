#!/bin/sh
# 주요 루트 음절 64개를 주요 루트 단어 316개(apmal_root/main316/words_316.txt)로 푼다.
# 국면마다 탐색 30분(1800초, 사용자의 질문당 30분 한도), 표 3072MB, 4개 동시. apmal_root/main316/run_config.json.
# 순서: 534단어 때 30분 안에 확정된 28개(같은지 확인) → 미확정이던 21개 → 나눠 풀어서 확정된 15개(같은지 확인).
# 다시 실행해도 됨(수락된 국면과 같은 한도로 미확정이 난 국면은 건너뜀).
set -e
cd "$(dirname "$0")/../../.."
M=apmal_root/main316
R=apmal_root/results
B=eoinjeong_root/shield/bin
SOLVER=$PWD/$B/solver_v5 VERIFY_V4=$PWD/$B/verify_v4 VERIFY_LOCK=$PWD/$B/verify.lock TT_SAVE_MAX=4000000 \
  python3 eoinjeong_root/tools/run_positions.py $M/plans/roots_main64_order.jsonl $R/main316_roots 1800 3072 4 \
  $M/words_316.txt 316 >> $R/main316_roots_run.log 2>&1
