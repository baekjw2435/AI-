# lad.sh 이름 글자 "쓴단어 전부(막은 것 포함)" "가정(꽝W,윤W,..)" 풀기초 되살리기초 "묶음,묶음" [일꾼] : 지는 단어를 막고 풀고(이름0) 한꺼번에 되살린다(이름1)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; n=$1; r=$2; U=$3; A=$4; N=${8:-1}
python3 lp/e34.py $n $r "$U" "$A" > lp/$n.e34 2>&1; [ -n "$UNB" ] && python3 -c "
u=set('$UNB'.split(',')); f='lp/$n.e'; e=[w for w in open(f).read().split(',') if w not in u]; open(f,'w').write(','.join(e))"
[ -n "$MORE" ] && echo -n ",$MORE" >> lp/$n.e
unset HOLE BLOCK; export LEM=2 VCHK=vchk3 XOPT="SEMI 0"; K=$(cat lp/k8.txt)
python3 - $n "$U" <<'P'
import sys; n,U=sys.argv[1:3]; U=set(U.split(',')); e=[w for w in open(f'lp/{n}.e').read().split(',') if w and w not in U and w not in open('lp/k8.txt').read().strip().split(',')]
L=set(open('lp/d0c.cand').read().split(',')); open(f'lp/{n}.w','w').write(','.join(e)); open(f'lp/{n}.cand','w').write(','.join(sorted(set(e))))
P
CAND=lp/$n.cand QY=$r QB="$K,$(cat lp/$n.w)" QU="$U" LIB= SAVE=${n}l EXEP=./lp/coreP12j python3 lp/par3.py ${n}a $N el_12 $5 ${n}_0 lp/d0.txt > lp/${n}a.log 2>&1
grep " 답 " lp/${n}a.log | tail -n 1; grep -q " 답 [0-9]* [WL]" lp/${n}a.log || exit 1
[ -n "$ONLY0" ] && exit 0
CAND=lp/$n.cand WORD="$(cat lp/$n.w)" LIB=$7 LONG=${LONG:-60} REM=2.2 NODEP=1 SWEEP=1 EXEP=./lp/coreP11 python3 lp/climb19.py ${n}b $N ${n}_0 $6 ${n}_1 lp/d0.txt > lp/${n}b.log 2>&1
grep "되살림\|끝 " lp/${n}b.log | tail -n 2 | cut -c1-200
