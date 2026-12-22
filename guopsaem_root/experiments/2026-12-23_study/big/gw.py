import sys; src=open('walk.py').read().replace("P='big/shard/all17'","P=sys.argv[1]"); exec(src.split("if __name__")[0])
sy=lambda y,g: G[g]
def nxt(y,fr,r): return [i for i in by[y,r] if inb(box(i)[2],fr)]
def play(fr,g): fr=fr[:]; fr[g]-=1; return fr
def reply(y,fr):
    o=set()
    for i in nxt(y,fr,1):
        for g,b in box(i)[3]:
            if fr[g]>0: o.add((g,S[box(b)[0]]))
    return o
fr=full[:]
A5={'면긍','면억','면쟁','면접시험','면혜'}
for w in gi:
    if w[0]=='면' and w not in A5: fr[gi[w]]-=1
r=nxt(S.index('면'),fr,0); print('뿌리',r[:3]); c=box(r[0])[2]; print('조건 수',len(c),'상한이 있는 조건',[(G[g][0],lo,hi) for g,(lo,hi) in c.items() if hi>=0][:30])
for w in sorted(A5):
    f2=play(fr,gi[w]); print(w,'→',{G[g][0] for g,t in reply(S.index(w[-1]),f2)})
