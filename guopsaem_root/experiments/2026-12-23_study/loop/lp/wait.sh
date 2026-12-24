#!/bin/bash
# wait.sh 초 기록:무늬 ... : 기록에 무늬가 새로 나오면 끝난다
T=$1; shift; declare -A c; for a in "$@"; do c[$a]=$(grep -cE "${a#*:}" lp/${a%%:*}.log); done; e=$((SECONDS+T))
while [ $SECONDS -lt $e ]; do for a in "$@"; do pgrep -f "lp/.*py ${a%%:*} " >/dev/null || { echo "꺼짐: ${a%%:*}"; break 2; }; [ $(grep -cE "${a#*:}" lp/${a%%:*}.log) -gt ${c[$a]} ] && { echo "새 소식: $a"; break 2; }; done; sleep 2; done; sleep 2
for a in "$@"; do echo "== ${a%%:*}"; grep -v "Broken\|Trace\|File\|C=Cores\|Exception ign\|후보\|자리 .*←" lp/${a%%:*}.log | cut -c1-${W:-280} | tail -n 5; done; date -u +%T
