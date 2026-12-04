#!/bin/sh
# 316단어 30분 계산(run_main316.sh)이 끝나면, 534단어 때 미확정이던 21개 중 그래도 미확정인 루트를 첫 수별로 나눠 4코어에서 묶음마다 6시간.
# 사용자 승인 2026-12-04: "하던대로 안되면 6시간 한도로 해봐". apmal_root/main316/run_config.json split.
# 다시 실행해도 됨(plan.json과 국면별 결과로 이어서 함).
set -e
cd "$(dirname "$0")/../../.."
M=apmal_root/main316
R=apmal_root/results
B=eoinjeong_root/shield/bin
SOLVER=$PWD/$B/solver_v5 VERIFY_V4=$PWD/$B/verify_v4 VERIFY_LOCK=$PWD/$B/verify.lock TT_SAVE_MAX=4000000 \
  python3 apmal_root/tools/split_roots.py $R/main316_split --parts 4 --hours 6 --tt-mb 3072 --jobs 4 \
  --dict $M/words_316.txt --nwords 316 --root-res $R/main316_roots/res --plan $M/plans/roots_undecided21.jsonl \
  --pass-limit 1800 --wait-for $R/main316_roots/DONE_roots_main64_order_1800s >> $R/main316_split_run.log 2>&1
