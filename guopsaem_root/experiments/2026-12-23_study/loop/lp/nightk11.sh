# nightk11.sh (일꾼 수는 lp/n2.kw, 오래 팔 길목과 초는 lp/n2.long 에 '번호 초' 로 적는다: 다른 것보다 먼저, 안 풀리면 지난 뒤 다시 다른 것과 번갈아) (뉘 길목은 맨 뒤로: 뉘 는 훔치기로 따로 다룬다. 일꾼 수 NKW. 본 계산기는 켜진 채로 이어 씀) (이웃 길잡이 kpn19, 반대로 나오면 뒤집어서 증명한 뒤 넘김, 풀린 자리와 가장 닮고, 닮은 길목이 주변에 많은 것부터) 끝시각(epoch) 첫번초 다음초 : 처음 해 보는 길목은 첫번초, 다시 하는 길목은 다음초. 길목 목록을 풀 때마다 새로 뽑아, 아직 안 해 본 것 가운데 가장 깊은 길목부터 kpn9 로 푼다. 풀리면 바로 본 계산기에 넘긴다(impk.sh).
# 못 푼 길목은 다른 것을 다 해 본 다음 다시. 본 계산기가 끝나 있으면 저장본에서 다시 켠다. 지우는 일은 하지 않는다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/envh.sh; export BLK=늠급 REV=뉘우춤; END=$1; T1=${2:-420}; T2=${3:-1200}; T=$T2; lg() { echo "$(TZ=Asia/Seoul date '+%m-%d %T') $*" >> lp/night9.log; }; touch lp/n2.try lp/n2.ok lp/n2.imp lp/n2.first
while pgrep -f "^bash lp/nightk([456789]|10).sh|^python3 lp/kpn" >/dev/null; do sleep 3; done; [ -e lp/night9.stop ] && mv lp/night9.stop lp/night9.stop_$(date +%s); lg 시작; LAST=0; touch lp/n2.long
while [ $(( $(date +%s)+T2 )) -lt $END ] && [ ! -e lp/night9.stop ]; do
  if ! pgrep -f "^python3 lp/[h]ub6.py gr2" >/dev/null; then [ -e lp/gr2.hdone ] && { lg "gr2 끝남"; break; }; lg "본 계산기 다시 켬"; echo 1 > lp/gr2.hw; NRG=0 NRW=0 GLW=0 PNW=2 bash lp/gogr2.sh; sleep 100; fi
  [ $(df --output=avail -m /tmp | tail -n 1) -lt 2000 ] && { lg 디스크모자람; break; }
  timeout 100 bash lp/lim.sh python3 lp/critls.py gr2 gp2c > lp/n2.o 2>&1; [ "$KPN" = waitk ] || timeout 100 bash lp/lim.sh python3 lp/ndist.py gr2 gp2c > lp/n3.o 2>&1      # 길게 풀기를 쉴 때는 거리 표를 다시 만들지 않는다(메모리 2GB, 7분마다)
  x=$(python3 -c "
import collections,pickle,os
o=pickle.load(open('lp/ndist.pkl','rb')); nb=pickle.load(open('lp/ndnb.pkl','rb')); D=lambda x:min([len(v[2])+1.25*len(v[3]) for v in o.get(x,[]) if v[0]] or [99])-min(6,.25*nb.get(x,[0,0,0])[2])
C=[l.split() for l in open('lp/gr2.crits')]; ok=set(open('lp/n2.ok').read().split()); sv=os.path.getmtime('lp/gr2.hs.npz'); im={l.split()[0]:float(l.split()[1]) for l in open('lp/n2.imp')}
lost=[c[0] for c in C if c[0] in ok and sv>im.get(c[0],0)+90]; ok-=set(lost)
if lost: open('lp/n2.ok','w').write(''.join(x+chr(10) for x in open('lp/n2.ok').read().split() if x in ok)); open('lp/n2.first','a').write(''.join(x+chr(10) for x in lost)); open('lp/night9.log','a').write('넘겼는데 기록되지 않아 다시 풀 길목 '+' '.join(lost)+chr(10))
fi=set(open('lp/n2.first').read().split()); t=collections.Counter(open('lp/n2.try').read().split()); Z=[(-(c[0] in fi and t[c[0]]<6),c[1]=='뉘',t[c[0]],D(int(c[0])),-int(c[3]),int(c[0])) for c in C if c[0] not in ok]
print(min(Z)[5] if Z else '')"); [ -z "$x" ] && { lg "해 볼 길목 없음"; sleep 60; continue; }
  T=$T1; grep -qx "$x" lp/n2.try && T=$T2
  export KW3=$(cat lp/n2.kw 2>/dev/null || echo 3); if [ $LAST = 0 ]; then while read a b; do [ -n "$a" ] && grep -q "^$a " lp/gr2.crits && ! grep -qx "$a" lp/n2.ok && { x=$a; T=$b; LAST=1; break; }; done < lp/n2.long; else LAST=0; fi
  I=$(grep "^$x " lp/gr2.crits | cut -d' ' -f2-); echo $x >> lp/n2.try; [ -e lp/kG.$x.out ] && mv lp/kG.$x.out lp/kG.$x.$(date +%s).out
  LIMKB=5000000 KP=${KPN:-kpn19} CM=mob ORD=max RA=0.3 B0=40 N=$x SH=0 LG=60 MLOW=4800 bash lp/runk2.sh $x $T kG > lp/night.o 2>&1; r=""
  F=lp/kG.$x.out
  if grep -q "^$x 답 반대" lp/kG.$x.out; then FLIP=1 LIMKB=5000000 KP=${KPN:-kpn19} CM=mob ORD=max RA=0.3 B0=40 N=$x.f SH=0 LG=60 MLOW=4800 bash lp/runk2.sh $x $T kG > lp/night.o 2>&1; F=lp/kG.$x.f.out; fi
  if grep -q "^$x 답 [WL]" $F; then r=$(bash lp/impk.sh $x $F 2>&1); case "$r" in 넘김*) echo $x >> lp/n2.ok; echo $x $(date +%s) >> lp/n2.imp;; esac; fi
  lg "$x $I | ${T}초 한도 | 길목 $(wc -l < lp/gr2.crits) | $(grep -hE "^$x 답" lp/kG.$x.out | cut -d' ' -f2-4) $([ $F != lp/kG.$x.out ] && echo "뒤집어서 $(grep -E "^$x 답" $F | cut -d' ' -f2-4)") | ${r:0:12}"
done; lg 끝
