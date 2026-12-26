# dog.sh : 실행기가 뜻밖에 죽으면 다시 켠다(많아야 5번)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; k=0; while [ $k -lt 5 ]; do sleep 60; tail -1 lp/pilot.log | grep -q "모든 단계 끝\|멈춤" && exit; pgrep -f "[l]p/pilot.py" > /dev/null || { k=$((k+1)); echo "$(TZ=Asia/Seoul date +%m-%d\ %T) 실행기가 꺼져 있어 다시 켬 $k" >> lp/pilot.log; setsid nohup python3 lp/pilot.py >> lp/pilot.o 2>&1 & }; done
