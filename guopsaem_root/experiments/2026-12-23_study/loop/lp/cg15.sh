#!/bin/bash
# cg15.sh 이름 최대MB : 메모리가 한도를 넘으면 그 climb15의 풀이기 가운데 가장 큰 것 하나만 끈다(일꾼이 새로 띄운다). 그래도 넘으면 기록만 남긴다
f=/sys/fs/cgroup/memory$(grep memory /proc/self/cgroup | cut -d: -f3)/memory.usage_in_bytes
while pgrep -f "lp/climb1[567].py $1 " >/dev/null; do m=$(($(cat $f)/1048576)); [ $m -gt $2 ] && { p=$(ps -eo pid,rss,args --sort=-rss | awk '/coreP6n/&&!/awk/{print $1;exit}'); echo "$(date -u +%T) ${m}MB 풀이기 $p 끔"; kill $p; sleep 20; }; sleep 2; done
