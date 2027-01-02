for sd in 1 2; do echo "활 200 - 0 0 $sd"; echo "활 200 m3.txt 3 0.1 $sd"; done | xargs -P 4 -L 1 python3 race.py
for sd in 1 2; do echo "득 1300 - 0 0 $sd"; echo "득 1300 m3.txt 3 0.1 $sd"; done | xargs -P 4 -L 1 python3 race.py
