# rs.sh 이름 : hub 를 멈추고(저장) 새 코드로 이어 돌린다. 환경은 부르는 쪽에서
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; touch lp/$1.hstop; for i in $(seq 60); do sleep 1; pgrep -f "[l]p/hub[3456]*.py $1 " >/dev/null || break; done; pgrep -f "[l]p/hub[3456]*.py $1 " && { echo 안멈춤; exit 1; }; mv lp/$1.hstop lp/$1.hstop.old; setsid nohup bash lp/keep.sh $1 ${2:-7200} > /dev/null 2>&1 &
