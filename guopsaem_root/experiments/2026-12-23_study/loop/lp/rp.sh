# rp.sh 새이름 옛이름 글자 "2단계 뒤에 쓴 단어" 초 "빌릴 상자" 묶음크기 "미룰 단어" [옵션] : 어느 자리의 계단이든 이어 한다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; export CZ=${CZ:-./lp/coreZ48c}; Z="$(cat lp/Zopt | sed "s/CKS 0.1/CKS 5/; s/LT0 40000/LT0 60/; s/RACE 4/RACE ${RC:-1}/; s/SMP 1/SMP ${SM:-0}/");S0 ${S0:-2};EXPN 0;EXW 0;REP 1;REP1 0.02;REP2 1;REP3 2;REPM 2;KF 150000${9:+;$9}"
rm -f lp/$1.ck lp/$1.ck.rest lp/$1.ck.ctl; unset FIRST UNB LAST; RESUME=$2 BOX=$6 CH=$7 DEFER=$8 ONE=1 DUMP= setsid nohup timeout $(($5+30)) python3 lp/ld.py $1 $3 "꾼둑,둑슨,슨몽,몽생미셸,셸락,$4" "" "" $5 20000 "$Z" > lp/$1.o 2>&1 &
