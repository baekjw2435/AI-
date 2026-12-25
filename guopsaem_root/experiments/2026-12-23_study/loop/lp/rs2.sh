# rs2.sh 앞이름 이어할이름 한도 [FIRST] [추가옵션] : 2단계(락) 계단을 새 풀이기로 이어 하기
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; export CZ=${CZ:-./lp/coreZ45}; Z="$(cat lp/Zopt | sed "s/CKS 0.1/CKS 5/; s/LT0 40000/LT0 $3/; s/RG 0.2/RG 0.1/");KF ${KF:-150000}${5:+;$5}"; unset LAST UNB; RESUME=$2 REORD=1 FIRST=$4 ONE=1 Y=락 Q="꾼둑,둑슨,슨몽,몽생미셸,셸락" B=운 bash lp/ldt.sh $1 40000 "$Z"
