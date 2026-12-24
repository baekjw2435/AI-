# askn.sh (NW=일꾼 수) 이름 글자 쓴단어,.. 초 묶음들(빈칸 구분) : 두루 통하는 상자를 그 자리에 맞춰 골라 싣고 일꾼 하나로 푼 뒤, 풀리면 근거를 채워 이름f 증명서로 만든다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/env.sh; export BLOCK=$B8; n=$1; [ -n "$SKG" ] || LIB= python3 lp/mkgen.py g$n ${KX:-10} lp/rsh.txt sa_0 "$B8,$3" $5 > lp/$n.gl 2>/dev/null
QY=$2 QB=$B8 QU=$3 GEN=g$n SAVE=${n}l EXEP=./lp/coreP12j nice python3 lp/par3.py $n ${NW:-1} sa_0 $4 ${n}_out lp/rsh.txt > lp/$n.log 2>&1
grep -q " 답 [0-9]* [WL]" lp/$n.log && nice python3 lp/fillgen.py ${n}_out ${n}f lp/rsh.txt ${5//gen:gsb/sbl} $(cat lp/fill.src) > lp/$n.fl 2>&1; echo done >> lp/$n.log
