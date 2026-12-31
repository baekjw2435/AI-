# bnrun6.sh 꼬리표 "환경1" "환경2" "환경3" : bn5 를 설정마다 하나씩 나란히 돌리고 다 끝나면 결과를 보인다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/envh.sh; export BLK=늠급 REV=뉘우춤; G=$1; shift; i=0
for c in "$@"; do env $c bash lp/lim.sh python3 lp/bn6.py gr2 gp2c 0 0.1 > lp/$G$i.out 2>&1 & i=$((i+1)); sleep 7; done; wait
i=0; for c in "$@"; do echo "== $c"; grep -v Highs lp/$G$i.out | cut -c1-130; i=$((i+1)); done; TZ=Asia/Seoul date +%T
