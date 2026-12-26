"""need.py 자리작업 [한도] : 막힌 자리마다 '아직 모르는 답'만 따라 내려가, 따로 풀 작은 자리(자리 + 뒤에 붙인 몇 수) 목록을 lp/자리작업.need 에 쓴다.
상대 차례면 모르는 답을 모두 보고, 우리 차례면 닮은 풀린 자리에서 이긴 답을 따라간다. 풀이를 한도(기본 2)번 못 한 자리만 한 층 더 내려간다"""
import sys,os,json; A=sys.argv[1]; LIM=int(sys.argv[2]) if len(sys.argv)>2 else 2; s=open('lp/fv.py').read()
s=s.replace("sv=f'{A}w{I}'","sv=f'{A}nd'"); a=s.index("import eng\nI,NN="); b=s.index("od,fr=live(); cov=set(OK)")
J=json.load(open(f'lp/{A}.lj')); pt=set(J['part'].values()); good=[g for g in J['good'] if g not in pt and os.path.exists(f'lp/{g}.ck')][-45:]; ST=J.get('st',{})
sys.argv=['fv.py','w',A,'0/1','9999',','.join([open(f'lp/{A}.cur').read().strip()]+good)]; exec(s[:s.index("if mode=='m':")]+s[a:b]); od,fr=live()
XS=[x for x in od if all(z in OK for g,z in B[x][2])]; print('읽음',f'{time.time()-t0:.0f}초 막힌 자리',len(XS),flush=True); nw=[g[0] for g in e.g]; memo={}; asked=[0]; BI={}
def ask_(p,y,sec=0.003):
    k=(y,tuple(sorted(p)))
    if k in memo and (memo[k][0] or memo[k][1]>=sec): return memo[k][0]
    pp=pre+p; e.p.stdin.write(f"-60 {e.S.index(y)} {len(pp)} {' '.join(map(str,pp))} 0 {sec} 20000\n"); e.p.stdin.flush(); r=e.p.stdout.readline().split(); v=r[0] if r and r[0] in 'WL' else None; BI[k]=r[2] if v else None; memo[k]=(v,sec); asked[0]+=1; return v
def moves(p,y):
    c=collections.Counter(pre+p); return [g for g in range(len(nw)) if y in eng.acc[nw[g]] and c[g]<len(e.g[g])]
def ms(v): return collections.Counter(base.path(par,v))
def near(x):
    ux=ms(x); c=[]
    for z in set(OK)|set(XS):
        if z!=x and B[z][0]==B[x][0] and B[z][1]==B[x][1]:
            u=ms(z); d=sum(((ux-u)+(u-ux)).values()); d<=8 and c.append((d+0.3*sum((u-ux).values()),z))
    return [z for d,z in sorted(c)[:60]]
IT=[]; NR={}; KY=lambda x,ext:f"{x}:"+','.join(nw[g] for g in ext)
def need(x,ext):
    p=list(base.path(par,x))+ext; y=nw[ext[-1]][-1] if ext else e.S[B[x][0]]; our=bool(B[x][1])^(len(ext)%2==1); v=ask_(p,y)
    if v: return
    key=f"{x}:"+','.join(nw[g] for g in ext); n=ST.get(key,0); zs=NR.setdefault(x,near(x))
    if len(ext)>9: return
    if our:
        kn=[z for z in zs if ask_(list(base.path(par,z))+ext,y)=='W']
        if ext and len(ext)>1 and n<LIM and kn: IT.append([x,[nw[g] for g in ext],kn[:6],n]); return
        mv=moves(p,y); cd=[]
        for z in kn[:12]:
            for g in moves(list(base.path(par,z))+ext,y):
                if g in mv and g not in cd and ask_(list(base.path(par,z))+ext+[g],nw[g][-1])=='L': cd.append(g)
        best=None
        for g in cd or mv:
            q=p+[g]; r=[ask_(q+[h],nw[h][-1]) for h in moves(q,nw[g][-1])]
            if 'L' in r: continue
            c=sum(1+2.0*ST.get(KY(x,ext+[g,h]),0) for h,w in zip(moves(q,nw[g][-1]),r) if w is None); best=min(best or (999,0,0),(c+0.4*(cd.index(g) if cd else 0),c,g))
        if best: need(x,ext+[best[2]])
        else: print('  길이 없음',x,key,'닮은 자리',len(kn),flush=True)
    else:
        for h in moves(p,y): need(x,ext+[h])
for x in XS:
    k=len(IT); need(x,[]); print(x,' '.join(nw[g] for g in base.path(par,x))[-50:],'작은 자리',len(IT)-k,[' '.join(i[1]) for i in IT[k:]][:8],f'물음 {asked[0]} {time.time()-t0:.0f}초',flush=True)
seen={}; O=[]
for i in sorted(IT,key=lambda i:(i[3],len(i[1]))): O.append(i)
GD={}      # 밑그림(닮은 자리의 증명)을 여기서 한 번에 뽑아 둔다
for i in O[:int(os.environ.get('NIT','14'))]:
    x,ext,zs,n=i; g=[]
    for z in zs[:3]:
        k=(z,tuple(ext))
        if k not in GD:
            p=list(base.path(par,z))+[e.gi[w] for w in ext]; y=ext[-1][-1]; memo.pop((y,tuple(sorted(p))),None); v=ask_(p,y); ID=BI.get((y,tuple(sorted(p)))); GD[k]=None
            if v:
                f=f'{A}G{len(GD)}'; e.p.stdin.write(f"-64 lp/{f}.ck 1 {ID}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{f}.all','w').write('\n'.join('/'.join(e.g[q]) for q in x_)); GD[k]=f
        g.append(GD[k])
    i.append(g)
print('밑그림',len(GD),f'{time.time()-t0:.0f}초',flush=True); json.dump([i for i in O if len(i)>4],open(f'lp/{A}.need','w'),ensure_ascii=False); e.p.kill()
