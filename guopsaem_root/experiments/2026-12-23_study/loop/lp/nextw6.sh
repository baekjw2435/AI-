# nextw6.sh 끝난이름 새바탕 "남은 막은 묶음" 다음이름 다음살릴것 : nextw5 와 같되, 디스크가 모자라면 기다리고, 다음 계산은 바로 내려가는 설정(PM 0.7)으로 keep.sh 로 켠다. 지우는 일은 하지 않는다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/envh.sh; A=$1; N=$2; X=$3; lg() { echo "$(TZ=Asia/Seoul date +%T) $*" >> lp/nextw.log; }
room() { w=0; while [ $(df --output=avail -m /tmp | tail -n 1) -lt $1 ]; do [ $w = 0 ] && lg "디스크 $1MB 가 빌 때까지 기다림"; w=1; sleep 5; done; }
while [ ! -e lp/$A.hdone ]; do sleep 5; done; sleep 5; lg "$A 끝남 답 $(cat lp/$A.hdone)"; [ "$(cat lp/$A.hdone)" = W ] || { lg "답이 이김이 아니라서 멈춤"; exit 1; }
room $(( $(stat -c %s lp/${A}R.ck)/1000000 + 500 ))
./lp/cmpct lp/${A}R.ck lp/$N.ck 4 100 > lp/$N.cmp 2>&1; lg "줄이기 $(tail -n 1 lp/$N.cmp | cut -c1-200)"
python3 lp/ckpipe.py $N 락 W "$PRE" "$X" > lp/ckp_$N.log 2>&1; r=$(tail -n 1 lp/ckp_$N.log); lg "검사 $N 막은 것 [$X] $r $(grep boxes lp/ckp_$N.log | cut -c1-120)"; [ "$r" = 통과 ] || exit 1
cp lp/${A}R.all lp/$N.all; i=0; : > lp/$N.st; : > lp/$N.ck.rest; for w in $(echo "$X" | tr , ' '); do i=$((i+1)); echo "$i $w" >> lp/$N.st; echo $i >> lp/$N.ck.rest; done
if [ -n "$4" ]; then
  room $(( $(stat -c %s lp/$N.ck)/1000000 + 3000 ))
  B2=$(echo "$X" | tr , '\n' | grep -vx "$5" | paste -sd, -); BLK="$B2" REV=$5 OPENBLAS_NUM_THREADS=1 python3 lp/pv.py $4 $N lp/$4.pv 6000 > lp/$4.pvo 2>&1; lg "배우기 $(head -n 1 lp/$4.pvo)"
  export PV=lp/$4.pv TL=0.06 PM=0.7 RS=10 X1=0.06 M0=0.012 PC0=0.1 UPN=3500 MB=3.2 LS=2,6 OP='NEAR 0;DN 300000;NDN 300000;PNS 1;PNQ 2000;PVL 1;PVN 0' BASE=$N CLS=$5 REV=$5 W=4 ST=15; setsid nohup bash lp/keep.sh $4 20000 > /dev/null 2>&1 & lg "$4 시작 ($5 살리기)"; fi
