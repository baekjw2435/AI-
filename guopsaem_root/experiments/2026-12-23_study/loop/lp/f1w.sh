# f1w.sh 바탕 앞이름 초 "상자" 단어.. : 단어 하나씩 잘게 풀기를 한 바퀴 돌리고 남은 자리를 보인다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; b=$1; p=$2; t=$3; x=$4; shift 4; export BASE=$b; i=0
for w in "$@"; do i=$((i+1)); a=$p$i; rm -f lp/$a.state lp/$a.cur lp/$a.n lp/$a.hist lp/$a.done; bash lp/fr.sh $a $w 1 $t $x 1; echo "== $w"; grep "뒤집힘\|!!!" lp/$a.hist | cut -c1-260; python3 lp/fs.py $a $b 12 | cut -c1-420; rm -f lp/${a}w0.ck; done > lp/$p.out 2>&1
