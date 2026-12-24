# go_s.sh 이름 일꾼 첫증명 초 새증명 단어들 묶음 [LONG] : 줄인 판(rsh)에서 락 들어오는 단어를 막아 둔 채 climb19로 되살리기
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/env.sh; export BLOCK=$B8 CAND=${CANDF:-lp/sb.cand} EXEP=${EXEP0:-./lp/coreP11} WORD=$6 LIB=$7 LONG=${8:-30} REM=${REM:-2.2} NODEP=1 SWEEP=1
python3 lp/climb19.py $1 $2 $3 $4 $5 lp/rsh.txt > lp/$1.log 2>&1
