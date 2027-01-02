#!/bin/bash
# restore.sh [놓을 곳] : 저장해 둔 구없샘 계산을 되살린다. 디스크 16GB, 메모리 16GB, 코어 4개를 생각하고 만든 것이다. 아무것도 지우지 않는다
# 놓을 곳을 안 적으면 도구들이 쓰는 원래 자리(/tmp/claude-0/s/277957607726/scratchpad)에 놓는다. 다른 곳에 놓으면 lp/*.sh 안의 자리 이름을 바꿔야 한다
set -e; H=$(cd "$(dirname "$0")" && pwd); D=${1:-/tmp/claude-0/s/277957607726/scratchpad}; mkdir -p "$D"; cd "$D"
[ -e indep/me/lp/gr2.hd ] && { echo "이미 있음: $D/indep/me/lp/gr2.hd (덮어쓰지 않고 그만둠)"; exit 1; }
cat "$H"/small.tar.xz.* | tar -xJf -; cd indep/me/lp
for f in $(cut -d' ' -f1 "$H/parts.txt"); do cat "$H/$f".xz.* | xz -dc -T0 > "$f"; done
sha256sum -c "$H/sha_raw.txt" --quiet && echo "모두 처음과 같음"
# gp2c.ck 와 gp2c.sbx 는 한 파일이다(몸통이 같다. README_KO.md 25-25)
ln gp2c.sbx gp2c.ck; touch gp2c.sbx
cd ..; g++ -O3 -march=native -std=c++17 -o lp/coreZ69 lp/coreZ75.cpp -lpthread; g++ -O2 -std=c++17 -o ../r5_chk/vchk3 ../r5_chk/vchk3.cpp -lpthread; echo "되살림 끝: $D/indep/me"
