# upall.sh 끝시각 : 컴퓨터가 다시 켜진 뒤 꺼져 있는 것만 이어 켠다(본 계산기 → 지켜보기 → 준비되면 오래 풀기·잎 훑기 둘·검사). 이미 도는 것은 건드리지 않는다. 지우는 일은 하지 않는다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; END=$1; run() { setsid nohup bash "$@" > /dev/null 2>&1 & }
pgrep -f "^python3 lp/[h]ub6.py gr2" >/dev/null || { [ -e lp/gr2.hdone ] && exit 0; NRG=0 NRW=0 GLW=0 PNW=2 bash lp/gogr2.sh > lp/hrs.o 2>&1; sleep 3; }
pgrep -f "^bash lp/[w]atch.sh" >/dev/null || run lp/watch.sh nightk11 lp/night9 $END
pgrep -f "^bash lp/[n]extw6.sh gr2" >/dev/null || run lp/nextw6.sh gr2 gp3c "늠급" gr3 늠급
pgrep -f "^bash lp/[a]utochk.sh" >/dev/null || run lp/autochk.sh $END
for i in $(seq 180); do S=$(stat -c %Y /proc/$(pgrep -f "^python3 lp/[h]ub6.py gr2" | head -n 1)); [ $(stat -c %Y lp/gr2.hlog) -gt $((S+20)) ] && tail -n 1 lp/gr2.hlog | grep -q "남은" && break; sleep 5; done
pgrep -f "^bash lp/[n]ightk11.sh" >/dev/null || KPN=waitk run lp/nightk11.sh $END 420 1200
pgrep -f "^bash lp/[l]eafp.sh" >/dev/null || run lp/leafp.sh $END "130 700"
for i in 1 2; do export CAP=80; [ $i = 2 ] && export CAP=160; pgrep -f "^bash lp/[n]ylite.sh 5 $END $i" >/dev/null || run lp/nylite.sh 5 $END $i; sleep 30; done
echo "$(TZ=Asia/Seoul date '+%m-%d %T') 모두 켬" >> lp/watch.log
