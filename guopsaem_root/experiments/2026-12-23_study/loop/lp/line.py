"""A가 막은 판에서 이기는 증명의 자리를 모두 적는다. line.py 수파일 덧붙임 더쓴 "쓴>글자:차례" """
import sys,json; sys.path[:0]=['.','lp']; from role import *
mf,ad,F,q=sys.argv[1],set(sys.argv[2].split(',')),[w for w in sys.argv[3].split(',') if w not in ('','-')],sys.argv[4]
a,y=q.split('>'); y,b=y.split(':'); b=int(b=='B'); used=[w for w in a.split(',') if w]; bs=set(NM+G+F); al=[w for w in WW if w not in bs]; key=lambda w:(tuple(acc[w]),w[-1]); d=json.load(open(mf)); M={key(w) for c in (d.values() if isinstance(d,dict) else [d]) for w in c}|{key(w) for w in ad if w in acc}
val={}; ex=collections.defaultdict(list); [ex[x].append(w) for w in al for x in acc[w]]; S=set(ex)|{w[-1] for w in al}; ch=True
while ch:
    ch=False
    for s in S:
        if s in val: continue
        if any(val.get(w[-1])=='L' for w in ex[s]): val[s]='W'; ch=True
        elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'; ch=True
M|={key(w) for w in al if val.get(w[-1])=='L'}; bw={w for w in al if key(w) not in M}; R=Role('',bw,used0=bs,tt=10); r=R.ask(used,y,b,3); print(r,R.nodes)
if r!='A': sys.exit()
R.p.stdin.write(f"-3 lp/_ln.raw 1 {R.id()}\n"); R.p.stdin.flush(); R.p.stdout.readline(); B={}
for l in open('lp/_ln.raw'):
    p,k=l.split('|'); p=p.split(); B[int(p[0])]=(int(p[1]),int(p[2]),[tuple(map(int,x.split(','))) for x in k.split()],p[4:])
print('상자',len(B)); st=[(tuple(used),y,b,R.id())]; seen=set()
while st and len(seen)<60:
    u,z,bt,bi=st.pop()
    if (frozenset(u),z,bt) in seen: continue
    seen.add((frozenset(u),z,bt)); ks=B[bi][2] if bi is not None else []
    print(' '.join(u),'→',z,'AB'[bt],'차례', '' if ks else '(닫힘) 조건: '+' '.join(R.g[int(t.split(',')[0])>>1][0]+t[t.index(','):] for t in (B[bi][3] if bi is not None else []))[:400])
    kd={g>>1:c for g,c in ks}
    if not ks: continue
    if bt==0:
        for g,c in kd.items():
            ws=[w for w in R.g[g] if w not in u]
            if ws: st.append((u+(ws[0],),ws[0][-1],1,c)); break
    else:
        for g in {R.cw[w]>>1 for w in ex.get(z,[]) if key(w) in M and w not in u and w in R.cw}:
            ws=[w for w in R.g[g] if w not in u]
            if ws: st.append((u+(ws[0],),ws[0][-1],0,kd.get(g)))
