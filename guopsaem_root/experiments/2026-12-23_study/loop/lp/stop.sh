# stop.sh 이름.. : 내가 띄운 계단(ld.py 이름)과 그 아래 계산기까지 함께 멈춘다
for n in "$@"; do for p in $(ps -eo pid,args | awk -v n="$n" '$2=="python3" && $3=="lp/ld.py" && $4==n {print $1}'); do for c in $(ps -eo pid,ppid | awk -v p=$p '$2==p {print $1}'); do for d in $(ps -eo pid,ppid | awk -v p=$c '$2==p {print $1}'); do kill -KILL $d; done; kill -KILL $c; done; kill -KILL $p; done; done
