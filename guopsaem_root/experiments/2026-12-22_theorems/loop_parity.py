"""LOOP-PARITY THEOREM (independent check, written from the rules).
v holds a loop word (v->v).  Let G' = everything reachable from v, without v's loops.  If every closed walk of G' through v has even length
(equivalently: the strongly connected part of G' containing v is bipartite and has no loops), and v has an ODD number of loops, the mover at v WINS.
Proof: parity => whenever v is reached again, it is the first player who holds it, so only he can ever play a loop.
  Let x = value of v with the loops deleted.  x = W: play that strategy; the opponent never holds v, so loops never matter.
  x = L (one loop): play the loop; the opponent holds v with no loop left: L.   (More loops: cancel in pairs.)"""
import random, sys
from functools import lru_cache
def run(seed, control):
    rng = random.Random(seed); n = rng.randint(3, 5); E = []
    side = [rng.randint(0, 1) for _ in range(n)]
    for _ in range(rng.randint(4, 10)):
        a, b = rng.randrange(n), rng.randrange(n)
        if control or side[a] != side[b]: E.append((a, b))
    E = [(a, b) for a, b in E if a != b or (control and a != 0)] + [(0, 0)] * rng.choice((1, 1, 3))
    E = tuple(sorted(E))
    @lru_cache(None)
    def win(v, left): return any(E[i][0] == v and not win(E[i][1], left[:k] + left[k + 1:]) for k, i in enumerate(left))
    return win(0, tuple(range(len(E)))), len(E)
for control in (0, 1):
    R = [run(s, control)[0] for s in range(4000)]
    print('control (parity condition dropped)' if control else 'theorem', 'positions', len(R), 'first player loses in', R.count(False))
