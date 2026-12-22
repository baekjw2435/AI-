from e3 import *
import grow
W=grow.sub(29)
def V(pos,fl=3,cap=200000):
    o=run([inp([w for w in W if w not in u],s) for u,s in pos],fl,cap,20); return [x.split(' static')[0] for x in o[:len(pos)]]
def line(txt,s):
    u=set()
    for w in txt.split(): assert w[0] in(s,conv(s)),w; u.add(w); s=w[-1]
    ms=[w for w in W if w not in u and w[0] in (s,conv(s))]
    seen={};
    for m in ms: seen.setdefault((m[-1]),m)
    ms=list(seen.values()); vs=V([(u|{m},m[-1]) for m in ms])
    print(txt,'-> holder',s,' '.join(m+':'+v.replace(' ','') for m,v in zip(ms,vs)),flush=True)
line('','면'); line('면대칭','면'); line('면대칭 칭칭','면'); line('면겅','면'); line('면사포구름','면'); line('면회객','면')
