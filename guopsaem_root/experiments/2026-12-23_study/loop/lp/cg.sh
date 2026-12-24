#!/bin/bash
# cg.sh 이름 최대MB : 묶음 메모리가 넘으면 그 이름의 pnt/ev만 멈춘다(상자 파일은 남긴다)
G=/sys/fs/cgroup/memory$(grep memory /proc/self/cgroup | cut -d: -f3)/memory.usage_in_bytes
while pgrep -f "pnt.py $1 " >/dev/null; do m=$(( $(cat $G)/1000000 )); if [ $m -gt $2 ]; then echo "$(date -u +%T) 메모리 $m MB: $1 멈춤"; pkill -f "pnt.py $1 "; pkill -f "[e]v.py $1w"; rm -f /dev/shm/$1w*; break; fi; sleep 2; done
