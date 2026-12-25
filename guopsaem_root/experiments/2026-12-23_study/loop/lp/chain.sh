# chain.sh 이름 시작바탕 글자 "무리1 무리2 .." 일꾼 바퀴 초 "더 빌릴 상자" : 바탕 증명에서 무리를 하나씩 되살린다(자리 단위). 풀리면 그 증명이 다음 바탕. PRE 필요. lp/이름.cstop 이 있으면 멈춤
M=/tmp/claude-0/s/277957607726/scratchpad/indep/me; cd $M; n=$1; b=$2; y=$3; q="$4"; w=$5; R=$6; T=$7; bx=$8; k=$(cat lp/$n.k 2>/dev/null || echo 0); lg=lp/$n.clog; say(){ echo "$(TZ=Asia/Seoul date +%T) $*" >> $lg; }; say "시작 바탕 $b 무리: $q"
for pass in 1 2 3; do fail=""; for c in $q; do [ -e lp/$n.cstop ] && { say 멈춤; exit; }; k=$((k+1)); echo $k > lp/$n.k; a=${n}x$k; rm -f lp/$a.state lp/$a.cur lp/$a.n lp/$a.hist lp/$a.done; export BASE=$b; t0=$(date +%s)
rm -f lp/$a.w1; RDY= bash lp/fr.sh $a $c 1 $T $b${bx:+,$bx} $w; [ -e lp/$a.done ] || RDY=1 bash lp/fr.sh $a $c $((R*pass)) $T $b${bx:+,$bx} $w
last=$(grep 덮임 lp/$a.hist | tail -1 | cut -c1-140); cur=$(cat lp/$a.cur 2>/dev/null)
if [ -e lp/$a.done ]; then nb=${n}b$k; BLK=$(python3 lp/cls.py $c) python3 lp/hd2.py $nb $y "" 60 $cur "S0 0" > lp/$nb.o 2>&1; if [ -s lp/$nb.ck ]; then python3 - $nb $c <<'P'
import os,sys,subprocess
L='lp/'; nb,c=sys.argv[1:]; r=subprocess.run(['python3','lp/cls.py',c],capture_output=True,text=True).stdout.strip().split(','); bn=os.environ['BASE']; fam={g.split('/')[0]:g for l in open(L+bn+'.st') for g in l.split()[1:]}; r=[w for w in r if w]
open(L+nb+'.st','w').write('\n'.join(f'{i+1} {fam[w]}' for i,w in enumerate(r))+'\n'); open(L+nb+'.ck.rest','w').write('\n'.join(str(i+1) for i in range(len(r)))+'\n')
P
say "★ 무리 $c 되살림 $(( $(date +%s)-t0 ))초 → $nb $(cut -c1-90 lp/$nb.o | tr '\n' ' ') | $last"; b=$nb; else say "무리 $c 뿌리 덮였는데 옮기기 실패 $(cat lp/$nb.o | cut -c1-200)"; fail="$fail $c"; fi
else say "무리 $c 못 끝냄 $(( $(date +%s)-t0 ))초 | $last"; fail="$fail $c"; fi
for i in 0 1 2 3; do rm -f $M/lp/${a}w$i.ck; done; [ -n "$cur" ] && rm -f $M/lp/$cur.ck
done; q="$fail"; [ -z "$(echo $q)" ] && break; say "바퀴 $pass 끝, 남은 무리:$q"; done; say "끝 바탕 $b 남은 무리:$q"
