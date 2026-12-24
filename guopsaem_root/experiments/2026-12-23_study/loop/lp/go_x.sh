# go_x.sh 이름 일꾼 첫증명 초 새증명 단어들 묶음 : climb19로 되살리기(d0 판, 락 단어까지 후보)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; unset HOLE BLOCK; export CAND=${CANDF:-lp/d0c.cand} LEM=2 VCHK=vchk3 EXEP=${EXEP0:-./lp/coreP11} XOPT="SEMI 0" WORD=$6 LIB=$7 LONG=${LONG:-30} REM=${REM:-2.2} NODEP=1 SWEEP=1
python3 lp/climb19.py $1 $2 $3 $4 $5 lp/d0.txt > lp/$1.log 2>&1
