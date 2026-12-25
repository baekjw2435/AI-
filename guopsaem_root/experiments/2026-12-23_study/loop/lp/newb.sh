# newb.sh 새이름 살린글자들 "빌릴 상자" 바탕 : 락 뿌리를 그 판에서 풀어 새 바탕(.ck .st .ck.rest .all)을 만든다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; rm -f lp/$1.ck.rest; CLS=$2 S0=100 CZ=./lp/coreZ48c bash lp/pr1.sh $1 락 "" 150 ${4:-r0b} "$3" "LT0 1;REP 1;REP1 0.02;REP2 0.5;REP3 1;REPM 1" > /dev/null
for i in $(seq 1 110); do sleep 1; [ -s lp/$1.ck.rest ] && [ -s lp/$1.ck ] && break; done; sleep 2; bash lp/stop.sh $1; echo "$1 남은 묶음 $(wc -w < lp/$1.ck.rest) 상자 파일 $(($(stat -c %s lp/$1.ck)/1000000))MB"; tail -1 lp/$1.o | cut -c1-200
