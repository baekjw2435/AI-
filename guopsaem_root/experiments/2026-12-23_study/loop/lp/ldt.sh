# ldt.sh 앞이름 초 "옵션" "옵션" .. : 같은 뿌리에서 계단 옵션 견주기 (끝까지 기다리지 않음)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; a=$1; t=$2; shift 2; C="홍대둑,둑슨,슨몽,몽둥이춤,춤가락,낙타사슴,슴뻑,뻑하면"; P=$(sed -n 3p lp/dz.st1 | cut -d" " -f2); P=${P%%,죽장망혜*}; O=${O:-꽝궤창윤륜곤겸빠빙웅억현격객냐몽맹벙찍}; B=${B:-꽝궤창윤륜곤겸빠빙웅억현격객냐몽맹벙찍촉락낙꽂}; i=0
for o in "$@"; do i=$((i+1)); (ONE=1 DUMP=1 CZ=${CZ:-./lp/coreZ9} setsid nohup timeout $((t+60)) python3 lp/ld.py $a$i ${Y:-죽} "${Q:-$C,$P,죽죽}" $B $O $t 20000 "$o" > lp/$a$i.o 2>&1 &); done
