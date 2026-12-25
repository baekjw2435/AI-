# resto.sh 이름 초 일꾼 "묶음들" : 이미 푼 이름_0 을 되살린다(lad.sh 의 둘째 단계만)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; n=$1; unset HOLE BLOCK; export LEM=2 VCHK=vchk3 XOPT="SEMI 0"
rm -f lp/$n.halt; CAND=lp/$n.cand WORD="$(cat lp/$n.w)" LIB=$4 LONG=${LONG:-30} REM=2.2 NODEP=1 SWEEP=1 EXEP=./lp/coreP11 python3 lp/climb19.py ${n}${SF:-b} $3 ${n}_0 $2 ${n}_1 lp/d0.txt > lp/${n}${SF:-b}.log 2>&1
grep "되살림\|끝 " lp/${n}${SF:-b}.log | tail -n 2 | cut -c1-200
