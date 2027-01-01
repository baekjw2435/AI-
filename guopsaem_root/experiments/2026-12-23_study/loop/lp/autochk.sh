# autochk.sh 끝시각 : 본 계산기에 넘긴 길목(lp/n2.ok) 가운데 아직 검사하지 않은 것을, 남은 메모리가 4.3GB 넘을 때 하나씩 따로 만든 검사기로 본다(chk3.sh). 통과하지 못하면 watch.log 에 '!!' 로 적는다.
# 통과한 상자 파일과 넘긴 지 15분 지난 잎 상자 파일은 xz 로 줄인다(30분의 1). 지우는 일은 하지 않는다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/envh.sh; export BLK=늠급 REV=뉘우춤; declare -A T; while [ $(date +%s) -lt $1 ] && [ ! -e lp/autochk.stop ]; do n=0
  for x in $(awk '{print $1}' lp/n2.ok | tac); do grep -q "^$x 통과.*fail 0" lp/chk3.log && continue; [ ${T[$x]:-0} -ge 3 ] && continue; [ -e lp/gr2.kpnbox$x ] || continue
    while [ $(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo) -lt 4300 ]; do sleep 5; done; while g=$(( $(date +%s)-$(stat -c %Y lp/gr2.hlog) )); [ $g -gt 50 ] && [ $g -lt 1800 ]; do sleep 5; done; T[$x]=$(( ${T[$x]:-0}+1 )); timeout 300 bash lp/chk3.sh $x > /dev/null 2>&1; n=1; grep -q "^$x 통과.*fail 0" lp/chk3.log || echo "$(TZ=Asia/Seoul date '+%m-%d %T') !! 검사 안 됨 $x (${T[$x]}번째)" >> lp/watch.log; sleep 2; done
  for f in $(ls lp/gr2.kpnbox* | grep -v "xz$" | head -n 40); do x=${f##*kpnbox}; grep -q "^$x 통과.*fail 0" lp/chk3.log && [ -n "$(find $f -mmin +15)" ] && nice xz -2 $f; done
  for f in $(find lp/gr2.nybox -type f -mmin +15 ! -name "*.xz" | head -n 60); do nice xz -2 $f; done
  [ $n = 0 ] && sleep 30; done
