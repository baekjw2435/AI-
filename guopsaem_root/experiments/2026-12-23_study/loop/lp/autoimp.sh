# autoimp.sh 끝시각 : 밤 계산에서 길목이 풀릴 때마다 그 상자를 impk.sh 로 바로 본 계산기에 넘긴다(본 계산기가 같은 것일 때만). 한 일은 lp/autoimp.log 에
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; touch lp/autoimp.done
while [ $(date +%s) -lt $1 ]; do
  sed -n 's/^[0-9-]* [0-9:]* \([0-9]*\) .* \1 답 [WL] .*/\1/p' lp/night.log | while read x; do
    grep -qx $x lp/autoimp.done && continue
    echo $x >> lp/autoimp.done; echo "$(TZ=Asia/Seoul date '+%m-%d %T') $x $(bash lp/impk.sh $x lp/kG.$x.out 2>&1)" >> lp/autoimp.log; sleep 40; done
  sleep 5; done
