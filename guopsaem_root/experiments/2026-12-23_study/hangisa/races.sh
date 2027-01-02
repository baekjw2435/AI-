# races.sh 일꾼수 초 모델 음절들 : 그냥 / 길잡이 두 세기 / 씨앗 둘
W=$1; T=$2; M=$3; shift 3
for s in "$@"; do for sd in 1 2; do echo "$s $T - 0 0 $sd"; echo "$s $T $M 1 0 $sd"; echo "$s $T $M 3 0.1 $sd"; done; done | xargs -P $W -L 1 python3 race.py
