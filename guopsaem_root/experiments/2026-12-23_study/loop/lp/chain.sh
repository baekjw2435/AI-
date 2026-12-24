#!/bin/bash
# chain.sh 앞계산 나온증명서 새이름 다음계산 다음단어 다음증명서 묶음들 : 앞 계산이 끝나 되살림이 나오면 두 검사기로 확인하고, 둘 다 통과할 때만 다음 단어를 건다
A=$1 X=$2 N=$3 B=$4 W=$5 Y=$6 L=$7
while pgrep -f "lp/climb17.py $A " >/dev/null; do sleep 2; done; sleep 2
[ -s lp/$X.cert.xz ] || { echo "되살림 없음"; exit 1; }
../r5_chk/vchk3 dict.txt lp/$X.grp lp/$X.syl <(xz -dc lp/$X.cert.xz) < lp/$X.q | tail -n 1 > lp/$N.chk1 & 
xz -dc lp/$X.cert.xz | ../../audit/a2/ax_main dict.txt lp/$X.syl lp/$X.grp lp/$X.q | grep QUERY > lp/$N.chk2 & wait
cat lp/$N.chk1 lp/$N.chk2
grep -q "ALL PROVED" lp/$N.chk1 && ! grep -q "NOT ALL" lp/$N.chk1 && grep -q "QUERY PROVED" lp/$N.chk2 || { echo "검사 안 됨"; exit 1; }
for e in cert.xz grp syl q; do ln -f lp/$X.$e lp/$N.$e; done
echo "검사 통과 → $N"; [ -s lp/$A.lib.xz ] && L=$L,$A
SWEEP=1 WORD=$W LIB=$L REM=1.5 setsid nohup python3 lp/climb17.py $B 4 $N 14000 $Y lp/root17.txt > lp/$B.log 2>&1 &
sleep 5; setsid lp/cg15.sh $B 13300 > lp/$B.cg 2>&1 & echo "시작 $B $W"
