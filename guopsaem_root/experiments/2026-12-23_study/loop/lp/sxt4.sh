cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/envh.sh; export BLK=늠급 REV=뉘우춤 CLS=뉘우춤 BASE=gp2c URF=lp/sxt.ur OP='NEAR 0;DN 300000;NDN 300000;PNS 1;PNQ 2000;PVL 1;PVN 0'
for z in 74 75; do for b in gcb16 gp2c; do echo "계산기 $z $b" >> lp/sxt4.o; CZ=./lp/coreZ$z SXMB=1000 timeout 300 python3 lp/sxtest.py sxt $b 40 >> lp/sxt4.o 2>&1; done; done; echo 시험끝 >> lp/sxt4.o
