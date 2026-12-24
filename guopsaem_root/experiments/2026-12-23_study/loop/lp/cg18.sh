#!/bin/bash
# cg18.sh 이름 최대MB : 메모리가 한도를 넘으면 가장 큰 풀이기(coreP*) 하나만 끈다(일꾼이 새로 띄운다)
f=/sys/fs/cgroup/memory$(grep memory /proc/self/cgroup | cut -d: -f3)/memory.usage_in_bytes
while pgrep -f "lp/climb1[5678].py $1 " >/dev/null; do m=$(($(cat $f)/1048576)); [ $m -gt $2 ] && { p=$(ps -eo pid,rss,args --sort=-rss | awk '$3 ~ /coreP[0-9]+n?$/{print $1;exit}'); echo "$(date -u +%T) ${m}MB 풀이기 $p 끔"; [ -n "$p" ] && kill $p; sleep 20; }; sleep 2; done
