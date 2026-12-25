# wt.sh 이름 최대초 : 계단이 끝나거나 죽거나 최대초가 되면 요약
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; n=$1; T=$(wc -l < lp/$n.st); for i in $(seq 1 $(($2/5))); do sleep 5; [ -e /proc/$(cat lp/$n.pid) ] || break; grep -q "남은 묶음:" lp/$n.o && break; done
N=5 bash lp/pg.sh $n | head -1 | cut -c1-500; echo "미룬 단계:"; grep "^## 묶음" lp/$n.err | awk '$4=="?"{print $3}' | sort -n | uniq -c | tail -15 | while read c i; do echo "$c회 $(sed -n "${i}p" lp/$n.st)"; done; tail -2 lp/$n.o | cut -c1-300; free -m | sed -n 2p; TZ=Asia/Seoul date
