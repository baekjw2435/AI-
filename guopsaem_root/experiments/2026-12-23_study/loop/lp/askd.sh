# askd.sh 이름 글자 쓴단어,.. 초 "묶음들" : 춤가락 판(d0, 꽝 단어 막음)에서 한 자리 풀기. env NW 일꾼 수, KX 더 쓰인 것으로 볼 단어 수
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; unset HOLE LIB; export BLOCK=$(cat lp/k8.txt) CAND=lp/d0b.cand LEM=2 VCHK=vchkS XOPT="SEMI 0"; n=$1; [ -n "$SKG" ] || LIB= python3 lp/mkgen.py g$n ${KX:-14} lp/d0.txt el_12 "$BLOCK,$3" $5 > lp/$n.gl 2>/dev/null
QY=$2 QB=$BLOCK QU=$3 GEN=g$n SAVE=${n}l EXEP=./lp/coreP12j nice python3 lp/par3.py $n ${NW:-1} el_12 $4 ${n}_out lp/d0.txt > lp/$n.log 2>&1; echo done >> lp/$n.log
