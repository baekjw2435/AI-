# impk.sh 길목번호 풀이기록 : kpn 이 내보낸 상자를 본 계산기에 넘긴다. 상자 번호는 그것을 만든 본 계산기에서만 맞으므로, 그 본 계산기가 아직 같은 것인지 확인하고, 아니면 넘기지 않는다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; l=$(grep "상자 내보내기" $2 | tail -n 1); set -- $1 $l; f=$4; base=$5; gen=$6
[ -s "$f" ] || { echo "상자 파일 없음: $l"; exit 1; }
M=$(for p in $(pgrep -f "coreZ69 100000"); do [ "$(ps -o ppid= -p $p | tr -d ' ')" = "$(pgrep -f '^python3 lp/[h]ub6.py gr2')" ] && echo $p; done | head -n 1)
[ "$M" = "$gen" ] || { echo "본 계산기가 바뀜: 지금 $M, 상자 $gen"; exit 2; }
[ -e lp/gr2.add ] && { echo "앞선 부탁이 남아 있음"; exit 3; }
echo "$f $base" > lp/gr2.add.t && mv lp/gr2.add.t lp/gr2.add && echo "넘김 $f $base $gen"
