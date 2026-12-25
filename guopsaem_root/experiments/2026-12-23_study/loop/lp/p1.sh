# p1.sh 이름앞 빌릴상자들 초 : 1단계(온전한 판의 면). 둑·꾼으로 이어지는 글자로 가는 단어를 모두 막고, 둑 단어부터 되살린다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; export CZ=${CZ:-./lp/coreZ44}; Z=$(cat lp/Zopt | sed "s/CKS 0.1/CKS 5/; s/LT0 40000/LT0 ${LT:-10}/; s/RG 0.2/RG 0.1/;s/RACE 4/RACE ${RC:-4}/;s/SMP 1/SMP ${SM:-1}/"); unset LAST UNB
FIRST=홍대둑,청둑,싹둑,운남바둑,접바둑,젖부둑,댕기망둑,못둑,삭둑,꾼둑 BOX=$2 ONE=1 Y=면 Q="," B=${BB:-댕젖못삭홍운갱굿꼽몽뭉빨샅싹윷응쟁접짐청행향홰회딴낚횡탐삽쌈푼폐험꽁딱억곤탁급격객창춤} bash lp/ldt.sh $1 $3 "$Z"
