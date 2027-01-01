# wkt.sh 결과파일 초 번호.. : 밤 계산을 지금 하는 것까지만 하고 쉬게 한 뒤, 새 계산기로 본 계산기를 다시 켜고, 막고 걷기를 시험하고, 밤 계산을 다시 켠다. NEWC=1 이면 계산기를 바꾼다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; O=$1; T=$2; shift 2; touch lp/night9.stop; while pgrep -f "^python3 lp/[k]pn|^bash lp/[n]ightk" >/dev/null; do sleep 3; done
if [ "$NEWC" = 1 ]; then cp lp/coreZ72 lp/coreZ69.new && mv lp/coreZ69.new lp/coreZ69; bash lp/hrs.sh; fi; sleep 20; for t in $(seq 400); do tail -n 1 lp/gr2.hlog | grep -q "남은" && break; sleep 2; done; sleep 10
(. lp/envh.sh; export BLK=늠급 REV=뉘우춤 IMP=1 HW=1; timeout 1500 python3 lp/wk.py gr2 gp2c $T 0 $* > $O 2>&1)
mv lp/night9.stop lp/night9.stop_$(date +%s); pgrep -f "^bash lp/[n]ightk" >/dev/null || setsid nohup bash lp/nightk11.sh 1798843800 420 1200 > /dev/null 2>&1 &
sleep 2; echo 시험끝
