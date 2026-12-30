# chain9.sh 끝날이름 묶음수 일꾼 : 둑슨 뒤 락(바탕 r0b)의 남은 묶음을 여럿씩 되살리는 실행기. 끝나면 줄이고(cmpct) 검사하고(ckpipe) 다음 묶음들을 시작한다
# 새 바탕 이름은 rb1, rb2, .., 돌리는 이름은 rc2, rc3, ..  지우는 일은 하지 않는다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; A=$1; K=$2; W=$3; B0=$4; I=$5; REV0=$6; export PRE='꾼둑,둑슨,슨몽,몽생미셸,셸락'; unset BLK; lg() { echo "$(TZ=Asia/Seoul date +%T) $*" >> lp/chain8.log; }
while :; do
  while [ ! -e lp/$A.hdone ]; do sleep 5; [ -e lp/chain8.stop ] && { lg 멈춤; exit 0; }; done; sleep 5; lg "$A 끝남 답 $(cat lp/$A.hdone)"; [ "$(cat lp/$A.hdone)" = W ] || { lg "답이 이김이 아니라서 멈춤"; exit 1; }
  X=$(python3 lp/cls.py "$REV0" $B0); N=rb$I
  ./lp/cmpct lp/${A}R.ck lp/$N.ck 4 100 > lp/$N.cmp 2>&1; lg "줄이기 $(tail -1 lp/$N.cmp | cut -c1-200)"
  python3 lp/ckpipe.py $N 락 W "$PRE" "$X" > lp/ckp_$N.log 2>&1; r=$(tail -1 lp/ckp_$N.log); lg "검사 $N 막은 묶음 $(echo "$X" | tr , '\n' | grep -c .)개 $r $(grep boxes lp/ckp_$N.log | cut -c1-120)"; [ "$r" = 통과 ] || { lg 검사에서멈춤; exit 1; }
  lg "큰 줄기 $(python3 lp/triv.py $N 2>&1 | tail -1 | cut -c1-300)"
  cp lp/${A}R.all lp/$N.all; i=0; : > lp/$N.st; : > lp/$N.ck.rest; for w in $(echo "$X" | tr , ' '); do i=$((i+1)); echo "$i $w" >> lp/$N.st; echo $i >> lp/$N.ck.rest; done
  [ -n "$X" ] || { lg "모두 되살림. 온전한 판"; exit 0; }
  REV0=$(echo "$X" | tr , '\n' | head -$K | paste -sd, -); I=$((I+1)); A=rc$I; B0=$N; B2=$(python3 lp/cls.py "$REV0" $N)
  BLK="$B2" REV="$REV0" OPENBLAS_NUM_THREADS=1 python3 lp/pv.py $A $N lp/$A.pv 6000 > lp/$A.pvo 2>&1; lg "배우기 $(head -1 lp/$A.pvo | cut -c1-100)"
  PV=lp/$A.pv TL=0.06 PM=0.7 RS=10 OP='NEAR 0;DN 300000;NDN 300000;PNS 1;PNQ 2000;PVL 1;PVN 0' BASE=$N CLS="$REV0" REV="$REV0" W=$W ST=15 X1=0.06 M0=0.012 PC0=0.1 UPN=3500 MB=3.2 setsid nohup bash lp/keep.sh $A 20000 > /dev/null 2>&1 & lg "$A 시작 ($REV0 살리기)"; sleep 3
done
