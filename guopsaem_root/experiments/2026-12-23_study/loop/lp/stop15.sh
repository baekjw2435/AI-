#!/bin/bash
# stop15.sh 이름 증명서 시작번호 새묶음 : 도는 climb15/16을 멈추고 더해진 상자를 저장한다(저장이 끝나야 공유 메모리를 지운다)
n=$1; ln -f /dev/shm/$n.lib /dev/shm/keep$n.lib && ln -f /dev/shm/$n.kdl /dev/shm/keep$n.kdl || exit 1
pkill -f "lp/[c]limb1[567].py $n "; sleep 2; pkill -x coreP6n; sleep 1; rm -f /dev/shm/${n}w* /dev/shm/$n.*
python3 lp/libsave.py keep$n 1 $2 $3 $4 lp/root17.txt 2>&1 | grep -v "Broken\|Exception ign" | tail -n 1
[ -s lp/$4.lib.xz ] && rm -f /dev/shm/keep$n.*
