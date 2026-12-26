# again.sh : 실행기를 곱게 멈춘 뒤 새 코드로 다시 켠다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; while pgrep -f "[l]p/pilot.py" > /dev/null; do sleep 2; done; rm -f $PWD/lp/pilot.stop $PWD/lp/*.lstop; setsid nohup python3 lp/pilot.py > lp/pilot.o 2>&1 & sleep 3; cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; setsid nohup bash lp/dog.sh > /dev/null 2>&1 &
