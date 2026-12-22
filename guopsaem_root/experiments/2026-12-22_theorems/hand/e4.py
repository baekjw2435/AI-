from e3 import *
W=load(24); P2=[w for w in W if w[-1]!='꾼' and w not in G]
def V(pos,fl=1,cap=100000):  # list of (used,holder)
    o=run([inp([w for w in P2 if w not in u],s) for u,s in pos],fl,cap)
    return [x.split(' static')[0] for x in o[:len(pos)]]
def kids(u,s):
    ms=[w for w in P2 if w not in u and w[0] in (s,conv(s))]
    return list(zip(ms,V([(u|{m},m[-1]) for m in ms])))
def line(txt,s):
    u=set()
    for w in txt.split(): assert w[0] in(s,conv(s)),w; u.add(w); s=w[-1]
    print(txt,'-> holder',s,V([(u,s)]),' good moves:',[m for m,v in kids(u,s) if v[0]=='L'],flush=True)
if __name__=='__main__':
    print(V([(set(),'면'),({'몽탄면'},'면'),({'몽둥이춤','춤가락','낙면'},'면'),({'몽둥이춤'},'면')]))
    for l in ['몽탄면 면사포구름','몽탄면 면회객','몽탄면 면사포구름 늠름 늠균','몽탄면 면사포구름 늠균 균탁','몽탄면 면사포구름 늠균 균핵균','몽탄면 면사포구름 늠균']: line(l,'몽')
