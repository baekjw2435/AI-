# kz.sh 이름앞.. : 내가 돌린 ld.py 작업을 멈춘다
for n in "$@"; do pkill -f "[l]d.py $n"; done; sleep 0.4; ps -eo pid,ppid,args | awk '$2==1' | grep "[c]oreZ" | awk '{print $1}' | xargs -r kill 2>/dev/null; true
