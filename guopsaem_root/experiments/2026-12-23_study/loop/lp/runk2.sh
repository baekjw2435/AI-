# runk.sh 길목 초 꼬리표 : 본 계산기가 다 실릴 때까지 기다렸다가 kpn4 를 일꾼 3으로 돌린다. 끝나거나, 메모리·디스크가 모자라거나, 본 계산기가 죽으면 알리고 끝난다(지우는 일 없음)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/envh.sh; export BLK=늠급 REV=뉘우춤; X=$1; T=$2; G=$3
for i in $(seq 90); do tail -n 40 lp/gr2.hlog | grep -qE "초 남은" && [ $(( $(date +%s)-$(stat -c %Y lp/gr2.hlog) )) -lt 40 ] && tail -n 1 lp/gr2.o >/dev/null && ! tail -n 1 lp/gr2.hlog | grep -q 저장 && break; sleep 3; done
TT=lp/$G.tt ORD=${ORD:-max} W=${KW3:-3} PT=$T SH=${SH:-1} LG=${LG:-300} bash lp/lim.sh python3 lp/${KP:-kpn5}.py gr2 gp2c $X 0.1 > lp/$G.${N:-1}.out 2>&1 & P=$!
( sleep 2; for q in $P $(pgrep -P $P); do echo 700 > /proc/$q/oom_score_adj; done ) 2>/dev/null &      # 메모리가 바닥나면 본 계산기보다 이것이 먼저 꺼지게
while kill -0 $P 2>/dev/null; do sleep 8; [ $(df --output=avail -m /tmp | tail -n 1) -lt 1500 ] && { echo 디스크모자람; break; }; [ $(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo) -lt 1700 ] && { echo 메모리모자람; break; }; pgrep -f "[l]p/hub6.py gr" >/dev/null || { echo 본계산기멈춤; break; }; done
if kill -0 $P 2>/dev/null; then for q in $(pgrep -P $P) $P; do kill $q 2>/dev/null; done; for i in 1 2 3 4 5; do kill -0 $P 2>/dev/null || break; sleep 1; done; for q in $(pgrep -P $P) $P; do kill -9 $q 2>/dev/null; done; fi      # 그만둘 때 켜 둔 것을 반드시 끈다(1월 2일 01:18: 안 끄고 다음 것을 켜서 셋이 쌓여 본 계산기가 꺼졌다)
TZ=Asia/Seoul date +%T; grep -v Highs lp/$G.${N:-1}.out | grep -E "^---|답 |상자|Error" | sed -E "s/'(빈손|물음|제자리 열쇠)': [0-9]+,? ?//g" | cut -c1-260 | tail -n 16; free -m | sed -n 2p; df -h /tmp | tail -n 1; grep -E "길목 [0-9]+" lp/gr2.hlog | tail -n 1 | cut -c1-60
