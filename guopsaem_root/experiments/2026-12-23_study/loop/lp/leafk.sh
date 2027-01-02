# leafk.sh 초 번 끝시각 : 막힌 뉘 길목의 가장 좋은 잎(lp/nyside.py 가 뽑은 것, 비 3~8)을 길게 푸는 도구(kpn19)로 하나씩 푼다. 풀리면 상자를 넘기고, 훑기(nylite)가 그 잎과 길목을 바로 다시 묻게 적는다
# 멈추기: lp/leafk.stop. 지우는 일은 하지 않는다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; T=$1; N=$2; END=$3; touch lp/leafk.try; lg() { echo "$(TZ=Asia/Seoul date '+%m-%d %T') $*" >> lp/leafk.log; }; lg "시작 ${T}초 ${N}번"
for i in $(seq $N); do
  [ -e lp/leafk.stop ] && break; [ $(( $(date +%s)+T )) -gt $END ] && break; (. lp/envh.sh; python3 lp/nyside.py > lp/nyside.out 2>&1)
  set -- $(python3 -c "
import json,collections
t=collections.Counter(l.split()[0] for l in open('lp/leafk.try')); c=collections.Counter(l.split()[1] for l in open('lp/leafk.try')); G=[g for g in json.load(open('lp/nyside.js')) if 3<=g[0]<8 and not t[g[2]]]
g=min(G,key=lambda g:(c[g[3]],-g[0])) if G else None; print(g[2],g[3],g[1],round(g[0],1)) if g else None"); x=$1; [ -z "$x" ] && { lg "할 잎 없음"; break; }
  echo "$x $2" >> lp/leafk.try; S=$(date +%s); LIMKB=5000000 KP=kpn19 CM=mob ORD=max RA=0.3 B0=40 N=$x SH=0 LG=60 MLOW=4800 KW3=2 bash lp/runk2.sh $x $T kG > lp/leafk.o 2>&1; r=""
  if grep -q "^$x 답 [WL]" lp/kG.$x.out; then r=$(bash lp/impk.sh $x lp/kG.$x.out 2>&1); case "$r" in 넘김*) sleep 20; echo "$x 0 99999 40 $(date +%s)" >> lp/nyleaf.pn;; esac; fi
  lg "$x $2 길목 $3 비 $4 | $(( $(date +%s)-S ))초 | $(grep -hE "^$x 답" lp/kG.$x.out | cut -d' ' -f2-4) | ${r:0:12} $(grep -hE '모자람|멈춤' lp/leafk.o | head -n 1)"
done; lg 끝
