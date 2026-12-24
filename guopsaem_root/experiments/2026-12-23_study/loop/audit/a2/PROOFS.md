# Rules 2, 3 and 4 of SPEC.md: statements and proofs

## Setting
A game G is a finite set of words; word w has a source set src(w) (syllables that may play it; can be 2 or 3 syllables
because conv is one-way) and one end e(w). A position is (x, M): x = received syllable, M = unused words.
A move at (x,M) plays w in M with x in src(w), giving (e(w), M-w). No move = loss. val(x,M) is W or L.
Words of one group have equal src and e, so val depends only on the count vector m. A box is a syllable y plus an interval
lo<=m<=hi per group. "Guaranteed" = lo>=1, "possible" = hi>=1. Counts only fall during play, so hi=0 stays 0 for ever, but
lo>=1 need NOT stay true after moves. That is the only delicate point about intervals.

Fix y and one count vector m in the box. All rule decisions use lo/hi only, so they are the same for every m in the box.
A step replaces G by G' = G minus some words. Invariant proved for every step:

 (I) for every position p reachable from (y,m) by moves of G', val_G(p) = val_G'(p).

(In G the deleted words are still unused at p.) If G0 > G1 > ... > Gk, a position reachable in Gk is reachable in every Gi,
so (I) composes: val_G0(p) = val_Gk(p) for every p reachable in Gk. No property of G has to survive a step: each step is
applied to the current smaller game with its own R, loops and doors.

## Restriction to R
R = syllables reachable from y along possible words of the current game. Play from (y,m) never leaves R, so words with no
source in R are never played and src(w) may be replaced by src(w)&R. Hence "playable only from z inside R" is as good as
"playable only from z". This holds for the root y only; nothing is claimed about other syllables.
Using a stale, too large R is also safe: it can only turn loops into doors, and if z != y is really reachable, the word that
reaches it is itself a door, so "one door" then still means one real way in.

## Rule 2 (closure)
T and V are built in order. x becomes T when no possible, not yet deleted word leaves x. x becomes V (if not T) when some
guaranteed, not deleted word w_x has x in src(w_x) and e(w_x) in T. All words ending in V are deleted. Give each T or V
syllable the time it was added: e(w_x) is older than x, and every possible word leaving a T syllable t ends in a V older than t.

(a) If the root is V it wins, if T it loses. Winner's strategy: at V syllable x play w_x; the opponent is at an older T syllable
and either has no word or goes to a still older V. Times strictly fall, so no V is visited twice.
Is w_x still unused when needed? Words played before were (i) the winner's w_x' with e(w_x') younger than x, while e(w_x) is
older than x, so a different end; (ii) the opponent's words, which end in V, while e(w_x) is in T, and T and V are disjoint.
So the initial guarantee is enough. One-way sharing does no harm: the argument compares ends, never sources.
(b) (I) holds. Let y be neither T nor V and p=(x,M) reachable in G' (no words into V). x is not V. No w_v has been played:
w_v is guaranteed and ends in T, so EVERY syllable in src(w_v) is V, and G'-play never stands on a V syllable.
So a deleted word played at p puts the opponent on V with all w_v intact, and by (a) the mover loses. Deleted words are thus losing
moves at every reachable p; induction on |M| gives val_G(p)=val_G'(p). QED

## Rule 3
Current game, restricted to R. Pure loop at z: e=z, src&R={z}. Door of z: e=z and some source in R other than z (it may also be
playable from z itself; it is then still a door). Loop count n exact (lo=hi for every loop group), doors counted by hi.

Lemma E (even loops may be deleted). Let the number of unused loops at z be even whenever play is not inside a loop exchange.
Whoever wins without the loops follows that strategy and answers each loop at z by another loop at z; an odd number is left right
after the opponent's loop, so an answer exists, and loops are playable from z only, so nobody can use one elsewhere. Hence
val with 2k loops = val with 0 loops, at every position reachable without loops, and (I) holds. QED
This does not use the number of doors: the spec's side condition (0 doors at y, 1 door elsewhere) is sufficient but not needed.
Note: the deleted loops are not "losing moves"; they are irrelevant to the value. That is all rule 4 needs.

Lemma O (odd loops, z=y, no doors => W). By Lemma E's pairing the value equals that with one loop. Once play leaves y it never returns
(no doors, loops only from y), so an unused loop then does not matter. If some non-loop move wins, play it. Otherwise play the
loop: the opponent stands at y with no loop, has only the non-loop moves, and all of them lose. QED

Lemma D (odd loops, z != y, doors at most 1 => the door may be deleted). z is entered only by the door d. At that moment all n loops are
unused (only playable at z) and no door is left (also when d is playable from z itself, since its single copy is spent), so by Lemma O
the player who receives z wins: playing d loses at every position reachable without d. As in 2(b), (I) holds. QED
If the door group has lo=0, hi=1 the argument is unchanged.

Lemma T (rule 5, end loops). Let z be in R, and let every possible word leaving z be a pure loop at z, with exact total n >= 1. The number of
doors is irrelevant. Until z is received for the first time none of the n loops is used (they are playable from z only). Once z is received,
play never leaves z: the players use the loops in turn and the one who finds none left loses. So the receiver of z wins iff n is odd.
 n odd: if z=y the root is W. Otherwise every door is a losing move at every position reachable without doors of z, so all doors of z may be
 deleted and (I) holds as in 2(b).
 n even: the loops may be deleted by Lemma E (which never used the number of doors); z then has no word and closure makes it T.
"All words leaving z" must be read inside R and must include words shared with other syllables: a shared word z..z is a door, so the rule
does not fire. QED

Several z may be treated in one round: deleting pure loops changes neither R nor the loops/doors of another syllable. After a door is
deleted R can shrink, so my checker deletes one door and then recomputes everything.

## Rule 4 (mixing with kids)
Let Gk be the reduced game and suppose each possible word g left at y in Gk has a kid box that is W and contains (e(g), m-g) for all m in
the box. (e(g), m-g) is reachable in Gk, so by (I) its value in Gk is W; hence every move at y in Gk loses, y is L in Gk, and L in
G0 by (I). If no word is left at y, y is L outright. This is where (I) for all reachable positions, not only the root, is needed.

## Induction and circular kids
Take any set S of boxes where each box is justified using kids in S. Induct on the number of unused words of a state: the kid is
used only for a state with one word less. So all boxes of S are true and circular references are harmless. The checker computes
the largest such S. A W box is never justified for a state with 0 words (it needs lo>=1 or an exact odd loop count).

## Verdict on the rules
Rules 2, 3 and 4 are true as written. The words "inside R only from z" are essential. Counterexample to the careless reading that counts
a word z..z also playable from another reachable syllable as a loop: y=낙, words A=낙-낙 and B=낙-락 (both also playable from 락).
Careless: one loop, no door, so W. Truth: A leaves the opponent at 낙 with B, who plays B and I receive 락 with nothing; B leaves the
opponent at 락, who plays A and I receive 낙 with nothing. So 낙 is L. The spec's definition makes A a door (락 is in R) and does not fire.
