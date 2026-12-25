# third.sh 이름앞 막힌목록 번호 넘기는단어 푸는초 일꾼 [마무리길] : 막힌 자리에서 셋째 락(또는 마무리길 끝 글자)의 답을 줄인 판에서 구한다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me
C="홍대둑,둑슨,슨몽,몽둥이춤,춤가락,낙타사슴,슴뻑,뻑하면,$(cat lp/dc_oth.txt)"; P=$(sed -n ${3}p $2 | cut -d' ' -f2)
T=${7:-락톤,톤팡질팡,팡팡,팡청현,현수무비락}; r=$(python3 -c "print('$T'.split(',')[-1][-1])")
ONLY0=1 bash lp/lad.sh $1$3 $r "$C,$P,$4,$T" "${AS:-꽝W,윤W,륜W,궤W,창W,곤W,겸W,현W,격W,웅W}" $5 0 "" $6 > lp/$1$3.o 2>&1
echo "$3 $4 $T :: $(head -n 1 lp/$1$3.o | cut -c1-60) $(grep ' 답 ' lp/$1$3.o | tail -n 1 | cut -c1-60)" >> lp/$1.sum
