# pr1.sh 이름 글자 "2단계 뒤에 더 쓴 단어" 초 [막을 것을 가져올 이름] [빌릴 상자] [옵션] : 한 자리만 따로 풀기(계산기 1개)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; export CZ=${CZ:-./lp/coreZ45}; K=${5:-gf1}; Z="$(cat lp/Zopt | sed "s/CKS 0.1/CKS 5/; s/LT0 40000/LT0 $4/; s/RACE 4/RACE ${RC:-1}/; s/SMP 1/SMP ${SM:-0}/");S0 ${S0:-2};EXPN 0;EXW 0${7:+;$7}"
export LAST=$(python3 - $K "$3" <<'P'
import sys
n=sys.argv[1]; us=set(sys.argv[2].split(',')); st=[l.split()[1].split('/') for l in open(f'lp/{n}.st')]; import os; r=[st[int(i)-1][0] for i in open(f'lp/{n}.ck.rest').read().split() if not us&set(st[int(i)-1]) and not any((len(c)==1 and st[int(i)-1][0][-1]==c) or c in st[int(i)-1] for c in os.environ.get('CLS','').split(',') if c)]; o=[w for w in os.environ.get('ORD','').split(',') if w in r]; print(','.join(o+[w for w in r if w not in o]))
P
); unset FIRST UNB; BOX=${6:-$K} ONE=1 Y=$2 Q="꾼둑,둑슨,슨몽,몽생미셸,셸락,$3" B=운 O=락 setsid true; ONE=1 DUMP= BOX=${6:-$K} setsid nohup timeout $(($4+30)) python3 lp/ld.py $1 $2 "꾼둑,둑슨,슨몽,몽생미셸,셸락,$3" "" "" $4 20000 "$Z" > lp/$1.o 2>&1 &
