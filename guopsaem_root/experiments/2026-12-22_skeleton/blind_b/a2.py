from g import *
# reachable word set from 면
seen={'면'};q=['면'];
while q:
    s=q.pop()
    for w in moves(s):
        if w[-1] not in seen: seen.add(w[-1]); q.append(w[-1])
print('reach syll',len(seen))
for s in sorted(seen,key=lambda s:len(moves(s))):
    m=moves(s); c=collections.Counter(w[-1] for w in m)
    print(s,conv(s) if conv(s)!=s else '',len(m),'in',len(End[s]),dict(c) if len(m)<60 else dict(c.most_common(60)))
