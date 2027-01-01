# zipold.sh : 지금 쓰지 않는 내 옛 저장본을 낮은 우선순위로 하나씩 압축한다(xz 는 다 된 뒤에만 원본을 바꿔 놓는다)
for f in r0b.ck c1.ck k1.ck m1.ck hh1_c4.ck hh1_c1.ck; do [ -e lp/$f ] && nice -n 19 xz -T1 -2 -M 300MiB lp/$f && echo "$(date +%T) $f $(stat -c %s lp/$f.xz)"; done; echo 끝
