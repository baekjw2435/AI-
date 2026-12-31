# contk.sh : 지금 도는 1시간 풀이가 끝나면, 못 풀었을 때 같은 길목을 55분 더 이어서 푼다. 풀렸거나 본 계산기가 죽었으면 그만둔다. 상자를 본 계산기에 넣는 일은 하지 않는다(사람이 보고 넣는다)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me
while pgrep -f "^python3 lp/[k]pn7.py" >/dev/null; do sleep 5; done; sleep 15
if grep -q "^1213418 답 [WL]" lp/kF.2.out; then echo 풀림; echo 3 > lp/gr2.hw; grep -E "답 |상자" lp/kF.2.out | cut -c1-200; sleep 3000; exit 0; fi
pgrep -f "[l]p/hub6.py gr" >/dev/null || { echo 본계산기멈춤; exit 0; }
KP=kpn7 CM=mob B0=60 N=3 SH=1 LG=120 bash lp/runk.sh 1213418 3300 kF
echo 3 > lp/gr2.hw
