# chk3.sh 번호.. : 넘긴 길목의 상자를 모두 뽑아(onex.py) 따로 만든 검사기로 본다(ckpipe.py, vchk3). 하나씩 차례로
for x in $*; do bash lp/lim.sh python3 lp/onex.py gr2 gp2c $x > lp/onex.$x.out 2>&1; ln -sf /dev/shm/one$x.ck lp/one$x.ck; bash lp/one$x.sh > lp/one$x.chk 2>&1; : > /dev/shm/one$x.ck; echo "$x $(tail -n 1 lp/one$x.chk) $(grep -m1 '^boxes' lp/one$x.chk | cut -c1-60)" >> lp/chk3.log; done; echo 끝 >> lp/chk3.log
