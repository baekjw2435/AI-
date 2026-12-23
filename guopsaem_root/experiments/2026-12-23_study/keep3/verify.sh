#!/bin/bash
# Re-check every certificate in this directory with checkers built from the sources here. Memory about 1 GB (all17_k2), 3-4 min on one core. usage: ./verify.sh [names...]
cd "$(dirname "$0")"; T=$(mktemp -d); g++ -O2 -march=native -o $T/v vchk.cpp || exit 1; g++ -O2 -march=native -o $T/vw vchkw.cpp || exit 1
[ $# = 0 ] && set -- $(ls *.cert.xz | sed 's/.cert.xz//'); bad=0
echo "dict sha256 $(sha256sum < dict.txt | cut -c1-16) (expected ac3c05d8d4b9ff77)"
for n in "$@"; do xz -dc $n.cert.xz > $T/c; D=dict.txt; G=groups.grp; W=$T/v; unset WORLDS SMALL
 case $n in P3n|P1m|b1|b2) W=$T/vw; export WORLDS=worlds.txt;; s6l) D=S_dict.txt; G=s6l.grp; export SMALL=1;; esac
 o=$($W $D $G syllables.syl $T/c < $n.q); r=$?; echo "$n $(basename $W) rc=$r | $(echo "$o" | grep ^boxes) | $(echo "$o" | tail -1) | unpacked sha256 $(sha256sum < $T/c | cut -c1-64)"; [ $r = 0 ] || bad=1; done
rm -rf $T; [ $bad = 0 ] && echo "ALL CERTIFICATES ACCEPTED" || echo "SOME FAILED"; exit $bad
