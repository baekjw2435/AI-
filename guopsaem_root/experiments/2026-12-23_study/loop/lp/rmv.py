"""이기는 쪽 B가 증명서에 나온 수(+바로 지는 글자로 가는 수+덧붙인 수)만 쓰게 하고 온전한 a형을 묻는다. rmv.py 수파일 최소횟수 총초 덧붙임단어,.. [더 쓴 단어,..]"""
import sys,json; sys.path[:0]=['lp']; from role import *
mv=json.load(open(sys.argv[1])); mn=int(sys.argv[2]); TT=float(sys.argv[3]); ad=set(sys.argv[4].split(',')); F=[w for w in (sys.argv[5].split(',') if len(sys.argv)>5 else []) if w]
u=set(NM+G+F); al=[w for w in WW if w not in u]
val={}; ex=collections.defaultdict(list)
for w in al:
    for x in acc[w]: ex[x].append(w)
S=set(ex)|{w[-1] for w in al}; ch=True
while ch:
    ch=False
    for s in S:
        if s in val: continue
        if any(val.get(w[-1])=='L' for w in ex[s]): val[s]='W'; ch=True
        elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'; ch=True
rep={}; [rep.setdefault((tuple(acc[w]),w[-1]),w) for w in WW]
ok=collections.defaultdict(set)
for y,c in mv.items():
    for w,n in c.items():
        if n>=mn: ok[y].add((tuple(acc[w]),w[-1]))
allow=lambda w: val.get(w[-1])=='L' or w in ad or any((tuple(acc[w]),w[-1]) in ok[x] for x in acc[w])
bw={w for w in al if not allow(w)}; R=Role('',bw,used0=NM+G+F,tt=14); print('B가 쓸 수 있는 단어',len(al)-len(bw),'/',len(al),'글자',R.n,flush=True)
T={l.split()[0]:l.split()[1] for l in open('lp/nx_5.q')}; Q=[((w,),w[-1],0) for w in ('늠름','첩첩','객객')]+[((),y,int(v=='W')) for y,v in T.items() if y in R.ix]; res={}; t0=time.time(); t=.05; SV=[]
while time.time()-t0<TT and len(res)<len(Q):
    for q in Q:
        if q in res or time.time()-t0>TT: continue
        r=R.ask(q[0],q[1],q[2],min(t,TT-(time.time()-t0)+.05))
        if r!='?': res[q]=r
        if r=='B': SV.append((R.id(),q[0],q[1],q[2]))
    c=collections.Counter(res.values()); print('%4.0f초 물음 %.2f초'%(time.time()-t0,t),dict(c),'모름',len(Q)-len(res),'목표',''.join(res.get(q,'?') for q in Q[:3]),flush=True); t*=2
print('막으면 못 이김:',' '.join(q[1]+'WL'[1-q[2]] for q in Q if res.get(q)=='A')[:500]); print('B 승 패:',''.join(q[1] for q in Q if res.get(q)=='B' and q[2]==0)); print('모름',''.join(q[1] for q in Q if q not in res))
if len(sys.argv)>6: R.save(sys.argv[6],SV)
