# tr8again.sh : 한 시간 한도로 돌던 tr8 이 풀지 못하고 끝나면 저장한 데서 이어 돌린다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; while pgrep -f "[l]p/hub5.py tr8 3600" >/dev/null; do sleep 3; done; sleep 2; [ -e lp/tr8.hdone ] && exit 0
export PRE='꾼둑,둑슨,슨몽,몽생미셸,셸락' CLS='칭탁,핀쌈,탁객,벽향,확청,춘청,홍쟁,견토지쟁'; export REV="$CLS" PV=lp/tr8.pv TL=0.06 PM=0.25 RS=10 OP='NEAR 0;DN 300000;NDN 300000;PNS 1;PNQ 2000;PVL 1;PVN 0' BASE=r0b W=1 ST=15; unset BLK
exec python3 lp/hub5.py tr8 20000 >> lp/tr8.o 2>&1
