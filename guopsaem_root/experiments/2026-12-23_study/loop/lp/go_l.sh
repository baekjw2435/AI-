# go_l.sh 이름 일꾼 첫증명 시간 단어파일 [묶음] : 춤가락 판(d0)에서 lad4 사다리
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; unset HOLE BLOCK LIB; export BASE0=lp/d0.txt CANDF=lp/d1.cand VCHK=vchk3 LEM=2 XOPT="SEMI 0" WF=$5 LONG=${LONG:-20} BN=${BN:-0}
exec python3 lp/lad4.py $1 $2 $3 $4 $(date -u -d "2026-12-25 02:00" +%s) "$6" > lp/$1.log 2>&1
