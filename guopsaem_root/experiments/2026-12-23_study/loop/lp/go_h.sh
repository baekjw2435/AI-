# go_h.sh 이름 일꾼 첫증명 초 새증명 단어들 묶음 : n 사다리에서 학산꽝 되살리기(막은 것: B8에서 학산꽝을 뺀 7개)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/env.sh; export BLOCK=${BL:-멩꽝,푼체꽝,꿍꽝,꿍꽝꿍꽝,또꼬냥꽝,또꼬망꽝,춤가락} CAND=${CANDF:-lp/h.cand} EXEP=${EXEP0:-./lp/coreP11} WORD=$6 LIB=$7 LONG=${LONG:-60} REM=${REM:-2.2} NODEP=1 SWEEP=1
python3 lp/climb19.py $1 $2 $3 $4 $5 ${BASEF:-lp/rshk.txt} > lp/$1.log 2>&1
