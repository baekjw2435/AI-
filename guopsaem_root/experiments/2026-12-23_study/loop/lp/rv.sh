# rv.sh 새이름 바탕 살릴단어(,..) 계속막을단어(,..) 초 : C0 의 락 자리에서 막은 단어를 하나씩 되살린다(계단 하나, 계산기 1개)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; n=$1; { echo "$3" | tr ',' '\n'; echo "$4" | tr ',' ' '; } | sed '/^$/d' > lp/$n.stf
env CZ=./lp/coreZ48c KEEPL="$4" STF=lp/$n.stf S0=2 bash lp/rp.sh $n $2 ${Y:-락} "${U:-낙면,면혜,혜휼,휼형,형틀,틀톱,톱톱,톱니형,형형,형개이삭,삭둑,둑지꽝,꽝꽝,꽝쇄,쇄쇄,쇄락}" $5 "${BX:-}" 0 '' "LT0 $5;CKS 0;LV1 12000000${X3:+;$X3}"
