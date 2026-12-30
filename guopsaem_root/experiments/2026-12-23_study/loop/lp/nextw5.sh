# nextw5.sh 끝난이름 새바탕 "남은 막은 묶음" 다음이름 다음살릴것 : 끝나기를 기다렸다가 줄이고, 검사하고, 통과하면 다음 단어를 hub5 로 시작한다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/envh.sh; A=$1; N=$2; X=$3; lg() { echo "$(TZ=Asia/Seoul date +%T) $*" >> lp/nextw.log; }
while [ ! -e lp/$A.hdone ]; do sleep 5; done; sleep 5; lg "$A 끝남 답 $(cat lp/$A.hdone)"; [ "$(cat lp/$A.hdone)" = W ] || { lg "답이 이김이 아니라서 멈춤"; exit 1; }
./lp/cmpct lp/${A}R.ck lp/$N.ck 4 100 > lp/$N.cmp 2>&1; lg "줄이기 $(tail -1 lp/$N.cmp | cut -c1-200)"
python3 lp/ckpipe.py $N 락 W "$PRE" "$X" > lp/ckp_$N.log 2>&1; r=$(tail -1 lp/ckp_$N.log); lg "검사 $N 막은 것 [$X] $r $(grep boxes lp/ckp_$N.log | cut -c1-120)"; [ "$r" = 통과 ] || exit 1
cp lp/${A}R.all lp/$N.all; i=0; : > lp/$N.st; : > lp/$N.ck.rest; for w in $(echo "$X" | tr , ' '); do i=$((i+1)); echo "$i $w" >> lp/$N.st; echo $i >> lp/$N.ck.rest; done
if [ -n "$4" ]; then
  B2=$(echo "$X" | tr , '\n' | grep -vx "$5" | paste -sd, -); BLK="$B2" REV=$5 OPENBLAS_NUM_THREADS=1 python3 lp/pv.py $4 $N lp/$4.pv 6000 > lp/$4.pvo 2>&1; lg "배우기 $(head -1 lp/$4.pvo)"
  export PV=lp/$4.pv TL=0.06 PM=0.3 RS=10 OP='NEAR 0;DN 300000;NDN 300000;PNS 1;PNQ 2000;PVL 1;PVN 0.1' BASE=$N CLS=$5 REV=$5 W=4 ST=20; setsid nohup python3 lp/hub5.py $4 20000 > lp/$4.o 2>&1 & lg "$4 시작 ($5 살리기)"; fi
