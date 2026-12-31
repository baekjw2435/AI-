# rate.sh : 실행기의 최근 흐름을 5분 간격으로 보인다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; grep -E "초 남은" lp/${1:-gr2}.hlog | tail -n ${2:-240} | awk 'NR%20==0' | grep -oE "^[0-9:]+|남은 [0-9]+ \(바탕 [0-9]+\) 새로 [0-9]+|나눔 [0-9]+|뿌리 [0-9]+" | paste - - - -
grep "바탕 길잡이" lp/${1:-gr2}.hlog | tail -n 1 | grep -oE "한도별.*"; grep "막힘 살핌" lp/${1:-gr2}.hlog | tail -n 1 | cut -c1-200; tail -n 1 lp/${1:-gr2}.o | cut -c1-160
