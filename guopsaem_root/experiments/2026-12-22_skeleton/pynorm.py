"""Second, separate implementation of the position reduction (plain Python sets), used only for checking.
Allowed steps, each a proved statement: drop words that cannot be reached; cancel u->v with v->u and loops in pairs (words playable from one reachable syllable only);
bottom-up win/loss labels; a syllable ahead whose loop is odd and which has one entering word, or whose strongly connected part is two-colourable with that single loop, is a win for its receiver."""
def norm(edges, avail, v, c):
    c = {g: k for g, k in enumerate(c) if k} if not isinstance(c, dict) else dict(c)
    while True:
        reach = {v}; q = [v]
        for x in q:
            for g in avail[x]:
                if g in c and edges[g][1] not in reach: reach.add(edges[g][1]); q.append(edges[g][1])
        S = {}
        for g in list(c):
            s = [x for x in edges[g][0] if x in reach]
            if s: S[g] = s
            else: del c[g]
        by = {}
        for g, s in S.items():
            if len(s) == 1: by.setdefault((s[0], edges[g][1]), []).append(g)
        def drop(L, k):
            for g in L:
                x = min(k, c[g]); k -= x; c[g] -= x
                if not c[g]: del c[g]
        changed = False
        for (a, b), L in by.items():
            n = sum(c[g] for g in L if g in c)
            if a == b:
                if n > 1: drop([g for g in L if g in c], n - n % 2); changed = True
            elif a < b and (b, a) in by:
                M = [g for g in by[b, a] if g in c]; k = min(n, sum(c[g] for g in M))
                if k: drop([g for g in L if g in c], k); drop(M, k); changed = True
        if changed: continue
        nxt = {x: set() for x in reach}; loop = {}; mixed = set()
        for g in c:
            t = edges[g][1]
            for x in S[g]:
                if x != t: nxt[x].add(t)
                elif len(S[g]) == 1: loop[x] = g
                else: mixed.add(x)
        lab = {}
        def spread():
            todo = True
            while todo:
                todo = False
                for x in reach:
                    if x in lab: continue
                    vals = [lab.get(y) for y in nxt[x]]
                    if 0 in vals: lab[x] = 1; todo = True
                    elif None not in vals and x not in mixed: lab[x] = int(x in loop); todo = True
        spread()
        while v not in lab:
            free = [x for x in reach if x not in lab]; new = set()
            doors = {}
            for g in c:
                t = edges[g][1]
                if t not in lab and any(x != t and x not in lab for x in S[g]): doors[t] = doors.get(t, 0) + c[g]
            for x in free:
                if x != v and x in loop and x not in mixed and doors.get(x) == 1: new.add(x)
            up = {x: [] for x in free}
            for x in free:
                for y in nxt[x]:
                    if y not in lab: up[y].append(x)
            for x in free:                                             # component of x = forward set ∩ backward set
                if x in new or x not in loop or x in mixed: continue
                def span(nb):
                    s = {x}; q = [x]
                    for a in q:
                        for b in nb(a):
                            if b not in lab and b not in s: s.add(b); q.append(b)
                    return s
                C = span(lambda a: nxt[a]) & span(lambda a: up[a])
                if any(y in mixed or (y in loop and y != x) for y in C): continue
                col = {x: 0}; q = [x]; ok = True
                for a in q:
                    for b in nxt[a]:
                        if b in C:
                            if b not in col: col[b] = 1 - col[a]; q.append(b)
                            elif col[b] == col[a]: ok = False
                if ok: new.add(x)
            if not new: break
            for x in new: lab[x] = 1
            spread()
        if v in lab: return c, lab[v]
        dead = [g for g in c if edges[g][1] in lab]
        if not dead: return c, -1
        for g in dead: del c[g]
