# gotr8.sh : r0b 의 첫 8묶음 계산을 저장하고 새 코드(두 방향 나눠 풀기)로 이어 켠다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me
# 저장본은 압축해 두었다: 먼저 푼다(디스크 2.8GB 필요)
[ -e /tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/tr8.hd ] || gzip -dkc /tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/tr8.hd.gz > /tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/tr8.hd
export CALX=gr1; export PRE='꾼둑,둑슨,슨몽,몽생미셸,셸락' CLS='칭탁,핀쌈,탁객,벽향,확청,춘청,홍쟁,견토지쟁'; export REV="$CLS" PV=lp/tr8.pv TL=0.06 PM=0.25 RS=10 X1=${X1:-0.06} M0=${M0:-0.012} PC0=${PC0:-0.1} UPN=${UPN:-3500} MB=${MB:-3.2} LS=2,6,18 OP='NEAR 0;DN 300000;NDN 300000;PNS 1;PNQ 2000;PVL 1;PVN 0' BASE=r0b W=1 ST=15; unset BLK
bash lp/rs6.sh tr8 40000
