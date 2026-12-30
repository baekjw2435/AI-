# fin5.sh : 면겅 되살리기(gyg)가 끝나면 묶고 검사해 면회객 자리의 조각으로 넣고 실행기를 다시 켠다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/envg.sh
while [ ! -e lp/gyg.done ]; do sleep 3; pgrep -f "[l]p/leaf.py gyg" >/dev/null || { sleep 5; [ -e lp/gyg.done ] || { echo "gyg 가 안 끝나고 멈춤"; exit; }; }; done
sleep 4; UW=$(echo "$PRE" | sed 's/,낙면,면회객$/,낙생면,면회객/'); Y=객 V=W UW="$UW" MORE=gcx20M87,gcx20X33 KEEP=1 python3 lp/fin5.py gyg gcx20Z1 > lp/fin5.log 2>&1; cat lp/fin5.log
if tail -1 lp/fin5.log | grep -q "^OK"; then echo "gcx20Z1 149412:면회객" >> lp/gcx20.add; rm -f /tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/gyg.sbx; bash lp/again.sh; echo "실행기 다시 켬"; fi
