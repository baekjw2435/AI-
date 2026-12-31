# watch.sh : 1분마다 본 계산기·밤 계산이 돌고 있는지, 나아가고 있는지 보고 lp/watch.log 에 적는다. 밤 계산이 끝도 멈춤도 아닌데 꺼졌으면 다시 켠다. 지우는 일은 하지 않는다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; NK=${1:-nightk7}; NL=${2:-lp/night7}; END=$3; lg() { echo "$(TZ=Asia/Seoul date '+%m-%d %T') $*" >> lp/watch.log; }; lg "지켜보기 시작 $NK"; n=0
while [ $(date +%s) -lt $END ] && [ ! -e lp/watch.stop ]; do
  h=$(pgrep -fc "^python3 lp/[h]ub6.py gr2"); k=$(pgrep -fc "^bash lp/[n]ightk"); a=$(( $(date +%s)-$(stat -c %Y lp/gr2.hlog) )); m=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo); d=$(df --output=avail -m /tmp | tail -n 1 | tr -d ' ')
  if [ $k = 0 ] && [ ! -e $NL.stop ] && ! tail -n 1 $NL.log | grep -qE " 끝$|모자람|끝남"; then lg "밤 계산이 꺼져 있어 다시 켬"; setsid nohup bash lp/$NK.sh $END 420 1200 > /dev/null 2>&1 & fi
  [ $a -gt 420 ] && lg "!! 본 계산기 기록이 ${a}초째 없음 (돌고 있는 것 $h)"; [ $m -lt 2200 ] && lg "!! 메모리 ${m}MB"; [ $d -lt 2300 ] && lg "!! 디스크 ${d}MB"
  [ $((n%10)) = 0 ] && lg "본계산기 $h 밤계산 $k 기록 ${a}초 전 메모리 ${m}MB 디스크 ${d}MB 푼 길목 $(wc -l < lp/n2.ok) | $(grep -E '길목 [0-9]+' lp/gr2.hlog | tail -n 1 | cut -c12-22) $(tail -n 60 lp/gr2.hlog | grep -oE '남은 [0-9]+ \(바탕 [0-9]+\)' | tail -n 1)"
  n=$((n+1)); sleep 60; done; lg "지켜보기 끝"
