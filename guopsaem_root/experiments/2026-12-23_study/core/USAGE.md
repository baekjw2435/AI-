# r6_core — faster box solver (`core`) : how to use it

Build: `g++ -O3 -march=native -o core core.cpp` (needs AVX-512: F, BW, VL, VPOPCNTDQ). Same line protocol as box14/rep4, so every old driver works.

    from stair import *                              # copy of r4/stair.py
    L=start(5,'',exe='./core',tt=24)                 # tt = table limit in millions of positions
    opt=lambda s: L.p.stdin.write('-20 '+s+'\n')     # options, any time
    opt('LIVE 60000')
    L.sett(20); r=L.ask2(used_words,'면')            # 'W' 'L' '?', receiver of the syllable
    L.id()                                           # box id for the certificate
    L.dumpall('x.cert',ids)                          # or dumpq.save(L,LOG,'name') -> .cert .grp .syl .q
Check: `./vchk6 dict.txt name.grp name.syl name.cert < name.q` (`vchk6` = r5_chk/vchk + loop parity; the unmodified vchk also accepts every
real-dictionary certificate made here because no syllable of the dictionary has two private loops), or `cert6.check` (Python, slow).

Options (`-20 NAME value`): LIVE = number of boxes kept in the lookup lists (default 100000; least used ones are dropped, boxes that a kept or answered
box refers to stay in memory so certificates remain complete); LR, PC = learning rate and weight of the learned value guess; NOISE n + SEED k = random
extra 0..n on the first pn/dn (for restarts); RST n = restart (empty table, keep boxes and learned weights) after n nodes, growing by RSG; EPS, MOB, SUM as
in df-pn; CLEAR 0 = empty the table; MAXTT m = table limit in millions; LEMMA 0/1/2 = no rule / one loop / loop parity.
Other commands: `-2 secs`, `-3 file n ids`, `-10 n ids` (keep only what these boxes need).

## What is new against rep4/box14
1. Lazy children. rep4 ran the full closure and a one-ply look-ahead for every child; 93 % of those evaluations found nothing. Now a child only gets a box
   lookup and a first pn/dn; the closure runs when the child is entered for the first time.
2. Bit-parallel incremental closure (rows of 256 bits, one journal instead of copying the state).
3. Box lists: per list 64 groups are bit-sliced (512 boxes per ~64 ORs), then one watched literal, then the full test.
4. Learned value guess: per syllable a linear function of the used words, trained online on every solved box (about 95 % right on searched nodes).
5. Box store clean-up by use count (LIVE), with real freeing of memory.
6. Cheapest box choice: cost of a condition = -log(frequency with which solved positions satisfy it).
7. Loop parity rule (proof below). It never fires in the real dictionary (no syllable has two private loops); it is only tested on random boards.

## Loop parity rule (proof)
Reduced game G (words already shown losing are deleted), current syllable y, R = syllables reachable in G. Let z in R have exactly n unused words that are
playable at z only (within R) and end in z, and let at most one unused word d (playable somewhere in R other than z) end in z; if z = y assume there is no d.
Claim: if n is odd, the receiver of z wins, so d loses (z != y) or y is won (z = y). If n is even, the n loops can be deleted without changing any value.
Proof. When z is received (z != y: through d, which is then used up; z = y: now), z can afterwards be entered only by its own loops. Let P_k be the position at z
with k loops left. A non-loop move m leads to a position from which z is never reached again, so its value does not depend on k. If some m wins, every P_k is W.
Otherwise P_0 is L and P_k is the opposite of P_{k-1}, so P_k is W exactly for odd k. In both cases P_k is W for odd k. For even k >= 2 a loop leads to P_{k-1} = W for
the opponent, so it loses; hence P_k has the value it has without loops. Positions with an odd number of loops arise only after such a losing move, so by induction on
the number of unused words all positions reachable without loop moves keep their value when the loops are deleted. QED. (If d is also playable at z it is used up
before z is first received, so it is not a loop there.) In boxes the count of every loop word group is fixed (lb = ub), d has ub 1, other words into z are used, dead or unreachable.

## Drivers
- `hub6.py`: class Climb (ask / solve / solve2 / hubs / save). `-30 <syllable index>` records the unsolved positions at that syllable, `-31 k` returns the k that
  took most nodes; `-30 -2` and `-32 k` do the same for the most often re-entered positions at any syllable (`knots.py`).
- `five6.py exe secs name order [times]`: five-word games with 착 (order = letters to leave out, `6` = also the six-word game). OPT='LIVE 60000'.
- `h4.py exe opt secs name 'letters'  z-list times`: splits every four-word game after the gate used by z into "first word x -> standard reply r(x)" and solves the parts.
  Standard replies after the gate, read off the certificates: 억 억패듯, 쟁 쟁볕, 험 험드럼, 긍 긍휼, 혜 혜휼 (before the gate: 억지꾼, 쟁기꾼, 험담꾼, 긍휼, 혜휼, 착즙 or 착샷).
- `pairs.py`, `trip.py`: pairs of {겅 대칭 벚 사}, triples of the eight words. `repl.py name k`, `repl2.py`: print the winning replies stored in a certificate.
- `tune.py`, `bench.py`, `ratio.py`: timing. `test6.py seed exe`: random boards against exhaustive search (answers, 20 random positions in every box, certificates).
Only one solver process at a time needs 1-1.5 GB with tt=6..8, 3.5 GB with tt=24.
Printed `p`/`d` of a '?' root are the values at the last time the root was updated; "33 d 1" just means that the single long dive never came back.

## Certificates kept here (xz; unpack with `xz -dk`; checked with the unmodified r5_chk/vchk: ALL PROVED)
- c56a: 285 queries, the five five-word games with 착 (all L). `python3 five6.py ./core 60 name 험쟁긍억혜` reproduces them in about 25 s.
- c5s: 221 queries, four-word games after the gate and their parts. cpair: 184 queries, pairs of {겅 대칭 벚 사} with one or two 꾼둑 words used. ct3: 200 queries, small ones.
