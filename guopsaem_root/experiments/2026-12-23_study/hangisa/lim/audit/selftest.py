#!/usr/bin/env python3
"""Self-test of check.py against a word-by-word brute force that shares no code with it.

usage: selftest.py [seed] [boards] [path of the checker to test]"""
import importlib.util, json, random, sys, os, tempfile
from collections import Counter
from functools import lru_cache

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
N = int(sys.argv[2]) if len(sys.argv) > 2 else 400
here = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[3] if len(sys.argv) > 3 else os.path.join(here, "check.py")
sp = importlib.util.spec_from_file_location("check_under_test", path)
C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
R = random.Random(seed)
sys.setrecursionlimit(10000)
BIG = (9, 13) if seed >= 100 else (4, 10)     # seeds from 100 on: larger boards
K = lambda w: w[0] + w[-1]


def sstr(s, used):
    c = Counter(K(w) for w in used)
    return s + "|" + ",".join(sorted("%s:%d" % x for x in c.items()))


def solver(board, U):
    """single words, sets of words; does the side to move win? P restricted to kinds U (None = all)"""
    @lru_cache(None)
    def win(s, t, used):
        for w in board.get(s, ()):
            if w in used or (t == "P" and U is not None and K(w) not in U): continue
            if not win(w[-1], "O" if t == "P" else "P", used | {w}): return True
        return False
    return win


def build_policy(board, U, start, first, win):
    """a winning policy, random among the winning moves, for the states that it reaches"""
    pol = {}; seen = set()
    todo = [(start, first, frozenset())]
    while todo:
        s, t, used = todo.pop()
        if (s, t, used) in seen: continue
        seen.add((s, t, used))
        ws = [w for w in board.get(s, ()) if w not in used]
        if t == "P":
            n = sstr(s, used)
            if n not in pol:
                pol[n] = K(R.choice([w for w in ws if K(w) in U and not win(w[-1], "O", used | {w})]))
            ws = [w for w in ws if K(w) == pol[n]]          # every word of the kind, to stress interchangeability
        for w in ws: todo.append((w[-1], "O" if t == "P" else "P", used | {w}))
    return pol


def playout(board, U, start, first, pol):
    """truth about a policy by playing out every line, word by word. -> (ok, max P moves, keys, states)"""
    keys = set(); states = set(); memo = {}
    def go(s, t, used):
        states.add((s, t, sstr(s, used)))
        if (s, t, used) in memo: return memo[s, t, used]
        ws = [w for w in board.get(s, ()) if w not in used]
        best = 0; ok = True
        if t == "P":
            k = pol.get(sstr(s, used))
            ws = [w for w in ws if K(w) == k] if k in U else []
            if not ws: ok = False
            else: keys.add(k)
        for w in ws:
            o, d = go(w[-1], "O" if t == "P" else "P", used | {w})
            ok &= o; best = max(best, d + (t == "P"))
        memo[s, t, used] = (ok, best)
        return ok, best
    ok, d = go(start, first, frozenset())
    return ok, d, len(keys), len(states)


def verdict(cert):
    """run the checker through a real file, as in real use"""
    p = os.path.join(tmp, "x.json")
    with open(p, "w", encoding="utf-8") as f: json.dump(cert, f, ensure_ascii=False)
    try: return True, C.check(C.load(p))
    except C.Reject as e: return False, e.args


def line_is_real(cert, args):
    """replay the reported line with single words and see that P is really stuck or misled at its end"""
    reason, line = args
    if line is None: return False
    s, t, used = cert["start"], cert["first"], set()
    for who, k in line:
        if who != t: return False
        ws = [w for w in cert["board"].get(s, ()) if w not in used and K(w) == k]
        if not ws: return False
        if t == "P" and (cert["policy"].get(sstr(s, used)) != k or k not in cert["allowed"]): return False
        used.add(ws[0]); s = ws[0][-1]; t = "O" if t == "P" else "P"
    if t != "P": return False
    k = cert["policy"].get(sstr(s, used))
    return k not in cert["allowed"] or not [w for w in cert["board"].get(s, ()) if w not in used and K(w) == k]


def rand_board():
    n = R.randint(3, 5); L = "가나다라마"[:n]
    words = []
    for _ in range(R.randint(*BIG)):
        a, b = R.choice(L), R.choice(L + "힣")
        words.append(a + "qwertyuiop"[sum(1 for w in words if K(w) == a + b)] + b)
    board = {s: [w for w in words if w[0] == s] for s in L}
    if R.random() < .5:                                     # initial-sound rule: s may also answer with words of t
        s, t = R.sample(L, 2); board[s] = board[s] + [w for w in words if w[0] == t]
    for s in list(board):
        if not board[s] and R.random() < .5: del board[s]
    return board


cnt = Counter(); bad = []
def expect(name, cert, want):
    """want True/False, or None = whatever the play-out says"""
    truth = playout(cert["board"], set(cert["allowed"]), cert["start"], cert["first"], cert["policy"])
    if want is not None and truth[0] != want: bad.append(("TEST ITSELF WRONG", name, cert)); return
    ok, r = verdict(cert)
    cnt[name, "must pass" if truth[0] else "must fail", "passed" if ok else "failed"] += 1
    if ok != truth[0]: bad.append((name, cert, r)); return
    if ok and (r["max_p"], r["keys"], r["states"]) != truth[1:]: bad.append((name + " STATS", truth, r))
    if not ok and not line_is_real(cert, r): bad.append((name + " LINE", cert, r))


with tempfile.TemporaryDirectory(dir=here) as tmp:
    made = tries = 0
    while made < N:
        tries += 1
        board = rand_board(); ks = sorted({K(w) for l in board.values() for w in l})
        U = {k for k in ks if R.random() < .6}
        start, first = R.choice(sorted(board) or ["가"]), R.choice("PO")
        win = solver(board, frozenset(U))
        pwins = win(start, first, frozenset()) == (first == "P")
        # the claim under study, on the way
        o = solver(board, None)(start, first, frozenset()) == (first == "P")
        cnt["claim", "restricted %s" % ("win" if pwins else "loss"), "original %s" % ("win" if o else "loss")] += 1
        cert = {"name": "t", "board": board, "start": start, "first": first, "allowed": sorted(U), "policy": {}}
        if not pwins:
            # P cannot win: give it the best legal policy there is, everywhere; it must be refused
            if cnt["hopeless board", "must fail", "failed"] >= N: continue
            pol = {}; todo = [(start, first, frozenset())]; seen = set()
            while todo:
                s, t, used = x = todo.pop()
                if x in seen: continue
                seen.add(x)
                ws = [w for w in board.get(s, ()) if w not in used and (t == "O" or K(w) in U)]
                if t == "P" and ws:
                    g = [w for w in ws if not win(w[-1], "O", used | {w})] or ws
                    pol.setdefault(sstr(s, used), K(R.choice(g)))
                for w in ws: todo.append((w[-1], "O" if t == "P" else "P", used | {w}))
            expect("hopeless board", dict(cert, policy=pol), False)
            continue
        pol = build_policy(board, U, start, first, win)
        cert["policy"] = pol
        if len(pol) < 2 and R.random() < .8: continue
        made += 1
        expect("correct policy", cert, True)
        # all reachable P states with their used words
        reach = {}; todo = [(start, first, frozenset())]; seen = set()
        while todo:
            s, t, used = x = todo.pop()
            if x in seen: continue
            seen.add(x)
            ws = [w for w in board.get(s, ()) if w not in used]
            if t == "P": reach[sstr(s, used)] = (s, used); ws = [w for w in ws if K(w) == pol[sstr(s, used)]]
            for w in ws: todo.append((w[-1], "O" if t == "P" else "P", used | {w}))
        assert set(reach) == set(pol)
        for st in R.sample(sorted(pol), min(4, len(pol))):
            s, used = reach[st]
            expect("deleted entry", dict(cert, policy={k: v for k, v in pol.items() if k != st}), False)
            free = {K(w): w for w in board.get(s, ()) if w not in used}
            change = lambda k: dict(cert, policy=dict(pol, **{st: k}))
            for k, w in sorted(free.items()):
                if k == pol[st]: continue
                if k not in U: expect("legal move outside allowed", change(k), False)
                elif win(w[-1], "O", used | {w}): expect("wrong (losing) move", change(k), False)
                else: expect("other winning move, entries may lack", change(k), None)
            full = {K(w) for w in board.get(s, ())} - set(free)
            for k in sorted(U):
                if k in full: expect("kind already used up", change(k), False)
                elif k not in free: expect("kind not sayable there", change(k), False)
            expect("nonsense key", change("zz"), False)
            expect("allowed kind taken out of allowed", dict(cert, allowed=sorted(U - {pol[st]})), False)
        # extra words for O
        L = sorted({c for w in sum(board.values(), []) for c in K(w)} | set(board))
        for _ in range(6):
            a, b = R.choice(L), R.choice(L)
            w = a + "#" + b
            nb = {s: list(l) for s, l in board.items()}
            for s in nb:
                if s == a or any(x[0] == a for x in nb[s]): nb[s].append(w)
            nb.setdefault(a, [w])
            lost = (solver(nb, frozenset(U))(start, first, frozenset()) == (first == "P")) is False
            # an extra word of a kind in U also serves P; either way the old policy is what is judged
            expect("extra word that breaks the win" if lost else "extra word, still winnable",
                   dict(cert, board=nb), False if lost else None)
        expect("other side first", dict(cert, first="O" if first == "P" else "P"), None)
        # files that must be refused before play
        many = [s for s, l in board.items() for w in l if sum(w in m for m in board.values()) > 1]
        if many:
            nb = dict(board); s = many[0]
            w = next(w for w in nb[s] if sum(w in m for m in nb.values()) > 1); nb[s] = nb[s] + [w[0] + "#" + w[-1]]
            ok, r = verdict(dict(cert, board=nb))
            cnt["syllables disagree on a kind", "must fail", "passed" if ok else "failed"] += 1
            if ok: bad.append(("partial kind", cert, r))

    # hand-made cases with an answer that is plain
    def hand(name, cert, want, **stats):
        ok, r = verdict(cert); cnt["hand: " + name, "must pass" if want else "must fail", "passed" if ok else "failed"] += 1
        if ok != want or any(r[k] != v for k, v in stats.items()): bad.append((name, cert, r))
    hand("P has no word at once", dict(name="h", board={"가": []}, start="가", first="P", allowed=[], policy={}), False)
    hand("O has no word at once", dict(name="h", board={"가": []}, start="가", first="O", allowed=[], policy={}), True,
         states=1, max_p=0, keys=0)
    # 25 words 가가, turn by turn: the one who starts says the last one. Counts reach two digits.
    b = {"가": ["가%d가" % i for i in range(25)]}
    p = {"가|" + ("가가:%d" % i if i else ""): "가가" for i in range(25)}
    hand("25 loops, P first", dict(name="h", board=b, start="가", first="P", allowed=["가가"], policy=p), True,
         states=26, max_p=13, keys=1)
    hand("25 loops, O first", dict(name="h", board=b, start="가", first="O", allowed=["가가"], policy=p), False)
    b = {"가": ["가%d가" % i for i in range(3000)]}
    p = {"가|" + ("가가:%d" % i if i else ""): "가가" for i in range(3000)}
    hand("3000 loops, deep line, O first", dict(name="h", board=b, start="가", first="O", allowed=["가가"], policy=p), True,
         states=3001, max_p=1500, keys=1)
    p2 = os.path.join(tmp, "dup.json")
    open(p2, "w").write('{"name":"h","board":{"가":[],"가":["가가"]},"start":"가","first":"O","allowed":[],"policy":{}}')
    try: C.check(C.load(p2)); ok = True
    except C.Reject: ok = False
    cnt["hand: syllable twice in the file", "must fail", "passed" if ok else "failed"] += 1
    if ok: bad.append("dup")

print("seed %d, boards drawn %d, winning boards used %d" % (seed, tries, made))
for k, v in sorted(cnt.items()): print("  %-38s %-16s -> %-14s %d" % (*k, v))
print("disagreements: %d" % len(bad))
for b in bad[:2]: print("   ", str(b)[:600])
sys.exit(1 if bad else 0)
