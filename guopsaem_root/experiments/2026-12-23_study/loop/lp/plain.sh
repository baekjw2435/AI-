# plain.sh 초 끝시각 : plain.py 가 끝나면 다시 켠다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/envh.sh; export BLK=늠급 REV=뉘우춤; while [ $(date +%s) -lt $2 ] && [ ! -e lp/plain.stop ]; do if pgrep -f "^python3 lp/[h]ub6.py gr2" >/dev/null; then timeout 3600 python3 lp/plain.py gr2 gp2c $1 $2 2>&1 | grep --line-buffered -v Highs >> lp/plain.log; fi; sleep 20; done
