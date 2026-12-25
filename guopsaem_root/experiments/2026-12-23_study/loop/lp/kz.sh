# kz.sh 이름앞.. : 내가 돌린 ld.py 작업을 멈춘다(작업마다 묶음 번호가 lp/이름.pid 에 있다)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me
for n in "$@"; do for f in lp/$n.pid lp/$n[0-9]*.pid; do [ -f $f ] || continue; g=$(cat $f); if ps -o args= -g $g 2>/dev/null | grep -q "[c]oreZ\|[l]d.py"; then kill -- -$g 2>/dev/null; fi; rm -f $f; done; pkill -f "[l]d.py $n"; done; true
