#!/bin/bash
# re-check every certificate in this directory with checkers built from the sources here
cd "$(dirname "$0")"; T=$(mktemp -d); g++ -O2 -march=native -o $T/v vchk.cpp; g++ -O2 -march=native -o $T/vE vchkE.cpp; g++ -O2 -march=native -o $T/vw vchkw.cpp
for x in *.cert.xz; do n=${x%.cert.xz}; xz -dc $x > $T/c
 case $n in c_*) W=$T/vw; export WORLDS=worlds.txt;; w1|w2|w3|wt|chf|xl2*|tr_*|l4_*) W=$T/vE;; *) W=$T/v;; esac
 echo "$n $(basename $W): $($W dict.txt groups.grp syllables.syl $T/c < <([ -f $n.q ] && cat $n.q || xz -dc $n.q.xz) | tail -1)"; done; rm -rf $T
