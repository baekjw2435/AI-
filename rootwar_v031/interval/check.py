"""Check recursive count conditions with spelling-level minimax, no solver imports."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path

rows = {}
for line in (Path(__file__).resolve().parents[1] / "roots.txt").read_text(encoding="utf-8-sig").splitlines():
    if line.strip():
        label, raw = line.split(":")
        rows[label.strip()] = {w.strip() for w in raw.split(",") if w.strip()}
vocab = set().union(*rows.values())


def require(value):
    if not value:
        raise RuntimeError("cross-check failed")


def triple_sets(m):
    # Empty positive part is allowed.
    return {frozenset(range(a, b + 1)) | zero
            for a in range(1, m + 2) for b in range(a - 1, m + 1)
            for zero in (frozenset(), frozenset({0}))}


@cache
def solve(at, remaining):
    # None of the six labels used here (가, 나, 다, 학, 급, 창) admits initial-sound variants.
    children = [solve(w[-1], remaining - {w}) for w in remaining if w[0] == at]
    if not children:
        return False, frozenset([0])
    return (any(not won for won, _ in children),
            frozenset(1 + n for _, depths in children for n in depths))


def series(name, start, variable, fixed, expected):
    outcomes, depths = [], []
    for m in range(len(variable) + 1):
        observed = {solve(start, frozenset(selected) | frozenset(fixed))
                    for selected in combinations(variable, m)}
        require(len(observed) == 1)
        win, lengths = observed.pop()
        require(len(lengths) == 1)
        outcomes.append(win)
        depths.append(next(iter(lengths)))
    require(depths == expected)
    wins = {i for i, w in enumerate(outcomes) if w}
    require(wins == {1, 3} and wins not in triple_sets(len(variable)))
    print(name, "plies", depths, "winner at remaining counts", sorted(wins))


groups = Counter((w[0], frozenset(rows.get(w[-1], ()))) for w in vocab)
require((len(vocab), len(groups), max(groups.values())) == (2280, 1739, 21))
print("words", len(vocab), "merged classes", len(groups), "max capacity", max(groups.values()),
      "classes >= 3", sum(c >= 3 for c in groups.values()))

bits = sum(m + 1 for m in groups.values())
print("mask widths", max(groups.values())+1, "bits max, all classes packed", bits,
      "bits =", (bits + 7)//8, "bytes; 32-bit dense", len(groups)*4, "bytes")
print("capacity distribution", sorted(Counter(groups.values()).items()))

series("synthetic loops", "가", ["가가", "가나가", "가다가"], [], [0, 1, 2, 3])
g = ["학교급", "학급", "학력급"]
fixed = ["급창", "급팽창", "창자학", "창학"]
require(set(g + fixed) <= vocab)
for s in "학급창":
    require(set(g + fixed) & rows[s] == {w for w in g + fixed if w[0] == s})
series("seven-word subset", "학", g, fixed, [0, 3, 6, 7])
# After the first move there are two fixed moves before revisiting 학.
allowed_loss = {i for i in range(3) if not solve("급", frozenset(g[:i]+fixed))[0]}
require(allowed_loss == {0, 2} and allowed_loss in triple_sets(3))
require({x+1 for x in allowed_loss} == {1, 3})
print("child losses at 급", sorted(allowed_loss), "lifted parent wins at 학", [1, 3])

# For two different classes, deleting a reply removes its other requirements too.
losses = {(i, j) for i, j in product(range(2), repeat=2)
          if not solve("가", frozenset(["가나"][:i] + ["나다"][:j]))[0]}
require(losses == {(0, 0), (0, 1), (1, 1)})
print("two-class joint loss counts", sorted(losses))

count = 0
for m in range(9):
    D = range(m+1)
    top = (1 << (m+1))-1
    shapes = triple_sets(m)
    require(all(x & y in shapes for x, y in product(shapes, repeat=2)))
    for mask in range(top+1):
        for universal in (False, True):
            actual = ((mask << 1) | int(universal)) & top
            expected = 0
            for n in D:
                allowed = universal if n == 0 else bool(mask & (1 << (n-1)))
                if allowed:
                    expected |= 1 << n
            require(expected == actual)
            count += 1
print("intersection checks PASS, one-class mask lifts PASS", count)
