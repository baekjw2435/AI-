# nightk.sh 끝시각(epoch) 초 : 밤 계산. 길목을 깊은 것부터 하나에 20분씩 kpn9 로 풀어 본다. 답 모음은 길목끼리 같이 쓴다. 본 계산기가 끝나 있으면 저장본에서 다시 켠다.
# 상자를 본 계산기에 넣지 않고, 지우는 일도 하지 않는다. 풀린 길목은 lp/night.log 에 적는다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; END=$1; T=${2:-1200}; lg() { echo "$(TZ=Asia/Seoul date '+%m-%d %T') $*" >> lp/night.log; }; lg 시작
for x in $(cat lp/night.list); do
  [ $(( $(date +%s)+T )) -gt $END ] && break; [ -e lp/night.stop ] && break
  if ! pgrep -f "^python3 lp/[h]ub6.py gr2" >/dev/null; then [ -e lp/gr2.hdone ] && { lg "gr2 끝남"; break; }; lg "본 계산기 다시 켬"; echo 1 > lp/gr2.hw; NRG=0 NRW=0 GLW=0 PNW=2 bash lp/gogr2.sh; sleep 100; fi
  [ $(df --output=avail -m /tmp | tail -n 1) -lt 2000 ] && { lg 디스크모자람; break; }
  LIMKB=4500000 KP=kpn9 CM=mob ORD=max RA=0.3 B0=60 N=$x SH=0 LG=120 bash lp/runk.sh $x $T kG > lp/night.o 2>&1
  lg "$x $(grep "^$x " lp/gr2.crits | cut -d' ' -f2-) | $(grep -E "^$x 답" lp/kG.$x.out | cut -c1-170) $(grep -cE 'Error' lp/kG.$x.out)"
done; lg 끝
