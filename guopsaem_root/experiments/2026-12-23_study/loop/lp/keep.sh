# keep.sh 이름 초 : hub5 를 돌리고, 잘못되어 꺼지면(끝난 것도 멈추라고 한 것도 아니면) 저장본에서 다시 켠다. 많아야 6번
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; for i in 1 2 3 4 5 6; do python3 lp/hub6.py $1 $2 >> lp/$1.o 2>&1; r=$?; [ $r = 0 ] && break; [ -e lp/$1.hdone ] && break; echo "$(TZ=Asia/Seoul date '+%m-%d %T') $1 꺼짐($r), $i번째 다시 켬" >> lp/keep.log; sleep 8; done
