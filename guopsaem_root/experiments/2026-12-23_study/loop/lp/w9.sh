# w9.sh 초 : w8.sh 와 같되, 풀이가 살아 있어도 6분 동안 새로 푼 자리 수가 그대로이면 "제자리"라고 알리고 끝난다(지우는 일 없음)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; t0=$(date +%s); H0=$(ls lp/gr[0-9].hdone lp/tr8.hdone lp/rc*.hdone 2>/dev/null | wc -l); last=; tl=$t0
while [ $(( $(date +%s)-t0 )) -lt $1 ]; do sleep 10; [ $(ls lp/gr[0-9].hdone lp/tr8.hdone lp/rc*.hdone 2>/dev/null | wc -l) -gt $H0 ] && { echo 단계하나끝남; break; }
a=$(pgrep -af "[l]p/hub6.py gr" | head -n 1 | awk '{print $4}'); if [ -z "$a" ]; then sleep 90; pgrep -f "[l]p/hub6.py gr" >/dev/null || { echo 첫계산멈춤; break; }; continue; fi
c=$(tail -n 60 lp/$a.hlog | grep "초 남은" | tail -n 1 | grep -oE "새로 [0-9]+|나눔 [0-9]+" | tr '\n' ' '); [ "$c" != "$last" ] && { last=$c; tl=$(date +%s); }; [ $(( $(date +%s)-tl )) -gt 360 ] && { echo "제자리: $a 가 6분 동안 그대로($c)"; break; }
[ $(df --output=avail -m /tmp | tail -n 1) -lt 1200 ] && { echo 디스크모자람; break; }; [ $(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo) -lt 900 ] && { echo 메모리모자람; break; }; done
TZ=Asia/Seoul date +%T; ls lp/*.hdone; for a in $(pgrep -af "[l]p/hub6.py gr" | awk '{print $4}'); do echo "== $a"; bash lp/rate.sh $a 200; done; free -m | sed -n 2p; df -h /tmp | tail -n 1
