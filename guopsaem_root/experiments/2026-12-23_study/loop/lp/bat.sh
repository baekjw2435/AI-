# bat.sh 초 막을것 빌릴것 글자 이름=단어.. : 여러 판의 첫 값을 나란히 구한다. 모두 끝나거나 시간이 다 되면 끝낸다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; S=$1 K=$2 BX=$3 Y=$4; shift 4; N=""
for a in "$@"; do n=${a%%=*}; N="$N $n"; RC=1 bash lp/pr1.sh $n $Y "${a#*=}" $S $K $BX "LT0 1"; done
for t in $(seq 1 $((S+8))); do sleep 1; c=0; for n in $N; do grep -q '^## 묶음' lp/$n.err && c=$((c+1)); done; [ $c = $# ] && break; done; sleep 2
for n in $N; do echo "$n $(grep '^## 묶음' lp/$n.err | head -1 | awk '{print $4,$5}')"; kill -KILL -- -$(cat lp/$n.pid) 2>/dev/null; done
