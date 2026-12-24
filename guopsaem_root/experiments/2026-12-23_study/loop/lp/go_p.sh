# go_p.sh 이름 글자 쓴단어,.. 일꾼 초 [gen] : 춤가락 판(d0)에서 par3로 한 자리 풀기
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; unset HOLE BLOCK LIB; export CAND=lp/d0b.cand LEM=2 VCHK=vchk3 EXEP=./lp/coreP12j XOPT="SEMI 0" QY=$2 QB= QU=$3 GEN=$6 SAVE=$1l
exec nice python3 lp/par3.py $1 $4 el_12 $5 $1_out lp/d0.txt > lp/$1.log 2>&1
