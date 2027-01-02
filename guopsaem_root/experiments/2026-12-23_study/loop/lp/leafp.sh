# leafp.sh 끝시각 "초 초 .." : leafk.sh 를 이어받는다. 막힌 뉘 길목의 가장 좋은 잎(비 3 이상)을 모두 짧게(첫 초) 한 번씩 길게 푸는 도구(kpn19)로 풀어 보고, 남은 것만 다음 초로 다시 푼다(1월 2일 18:25, 오래 풀기 45번의 기록에서 처음 2분이 하나 푸는 데 가장 쌌다)
# 몇 번째 바퀴까지 했는지는 lp/leafp.try(번호 바퀴 글자들)에 적는다. 멈추기: lp/leafp.stop. 지우는 일은 하지 않는다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; END=$1; TS=($2); touch lp/leafp.try; lg() { echo "$(TZ=Asia/Seoul date '+%m-%d %T') $*" >> lp/leafk.log; }
while pgrep -f "^bash lp/[l]eafk.sh" >/dev/null; do sleep 2; done; lg "두 바퀴로 시작 ${TS[*]}초"
while [ ! -e lp/leafp.stop ] && [ $(( $(date +%s)+150 )) -lt $END ]; do
  pgrep -f "^python3 lp/[h]ub6.py gr2" >/dev/null || { sleep 30; continue; }
  (. lp/envh.sh; python3 lp/nyside.py > lp/nyside.out 2>&1)
  set -- $(python3 -c "
import json,collections
t=collections.Counter(); c=collections.Counter()
for l in open('lp/leafp.try'): q=l.split(); t[q[0]]=max(t[q[0]],int(q[1])); c[q[2],int(q[1])]+=1
G=[g for g in json.load(open('lp/nyside.js')) if g[0]>=3 and t[g[2]]<${#TS[@]}]
g=min(G,key=lambda g:(t[g[2]],c[g[3],t[g[2]]+1],-g[0])) if G else None; print(g[2],g[3],g[1],round(g[0],1),t[g[2]]+1) if g else None"); x=$1
  [ -z "$x" ] && { sleep 300; continue; }
  T=${TS[$(( $5-1 ))]}; [ $(( $(date +%s)+T+30 )) -gt $END ] && break; echo "$x $5 $2" >> lp/leafp.try; S=$(date +%s); LIMKB=5000000 KP=kpn19 CM=mob ORD=max RA=0.3 B0=40 N=$x SH=0 LG=60 MLOW=4800 KW3=2 bash lp/runk2.sh $x $T kL > lp/leafk.o 2>&1; r=""
  if grep -q "^$x 답 [WL]" lp/kL.$x.out; then r=$(bash lp/impk.sh $x lp/kL.$x.out 2>&1); case "$r" in 넘김*) sleep 20; echo "$x 0 99999 40 $(date +%s)" >> lp/nyleaf.pn;; esac; fi
  lg "$x $2 길목 $3 비 $4 | $(( $(date +%s)-S ))초 | $(grep -hE "^$x 답" lp/kL.$x.out | cut -d' ' -f2-4) | ${r:0:12} $(grep -hE '모자람|멈춤' lp/leafk.o | head -n 1)"
done; lg 끝
