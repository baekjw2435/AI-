#!/bin/bash
# 증가율 측정: 같은 엔진·TT 2048MB, 새 출력 폴더, 시간 ×1/×4/×16
K=/home/claude/r4/kk/kkroot; D=/home/claude/data/roots.txt; B=/home/claude/xai/bench; O=/home/claude/r4/growth
run() { # name file start sec
  rm -rf /tmp/gr_$1_$4; $K $2 --out /tmp/gr_$1_$4 --start $3 --time $4 --tt-mb 2048 --no-proof 2>&1 | grep -E "진척|^$3\s" | sed "s/^/[$1 ${4}s] /" >> $O/growth.log
}
: > $O/growth.log
for t in 15 60 240; do run 면 $D 면 $t & run 쌈 $D 쌈 $t & wait; done
for t in 15 60; do run sub70 $B/sub_70.txt 름 $t & done; wait
run sub70 $B/sub_70.txt 름 240
echo DONE >> $O/growth.log
