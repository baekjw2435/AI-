"""need.py 자리작업 [한도] : 막힌 자리마다 '아직 모르는 답'만 따라 내려가, 따로 풀 작은 자리(자리 + 뒤에 붙인 몇 수) 목록을 lp/자리작업.need 에 쓴다.
상대 차례면 모르는 답을 모두 보고, 우리 차례면 닮은 풀린 자리에서 이긴 답을 따라간다. 풀이를 한도(기본 2)번 못 한 자리만 한 층 더 내려간다"""
import sys,os,json; A=sys.argv[1]; LIM=int(sys.argv[2]) if len(sys.argv)>2 else 2; s=open('lp/fv.py').read()
s=s.replace("sv=f'{A}w{I}'","sv=f'{A}nd'"); a=s.index("import eng\nI,NN="); b=s.index("od,fr=live(); cov=set(OK)")
J=json.load(open(f'lp/{A}.lj')); pt=set(J['part'].values()); good=[]; sz_=0
for g in reversed(J['good']):
    if g in pt or not os.path.exists(f'lp/{g}.ck') or len(good)>=200: continue
    z_=os.path.getsize(f'lp/{g}.ck')
    if sz_+z_<=700e6: good.append(g); sz_+=z_
good.reverse(); ST=J.get('st',{}); RS=J.get('res',{}); RW={}
for k_,(n_,l_) in RS.items():      # 단어 몇 개만 막고 풀린 조각: 그 증명을 빌려 주고, 아래 조각의 밑그림으로도 쓴다
    try: st_=[l.split()[1:] for l in open(f'lp/{n_}.st')]; w_=[g.split('/')[0] for i in open(f'lp/{n_}.ck.rest').read().split() for g in st_[int(i)-1]]
    except Exception: continue
    w_=[w for w in w_ if w not in os.environ['BLK'].split(',')]
    if 0<len(w_)<=12 and os.path.exists(f'lp/{n_}.ck'): RW[k_]=w_; good.append(n_)
sys.argv=['fv.py','w',A,'0/1','9999',','.join([open(f'lp/{A}.cur').read().strip()]+good)]; exec(s[:s.index("if mode=='m':")]+s[a:b]); od,fr=live()
XS=[x for x in od if all(z in OK for g,z in B[x][2])]; nx_=len(XS); XS=sorted(XS,key=lambda x:-len(base.path(par,x)))[:40]; print('읽음',f'{time.time()-t0:.0f}초 막힌 자리',nx_,'이번에',len(XS),flush=True); nw=[g[0] for g in e.g]; memo={}; asked=[0]; BI={}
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
BM={}
def cst(k,W):      # 거의 닫힌 길(단어 몇 개만 막고 풀린 조각이 있는 길)을 먼저 판다
    if any(z.startswith(k) for z in RW): return 0.3
    return 1+(2.0*ST.get(k+'#',0) if W else 5.0*ST.get(k,0))
def askB(p,y,W):
    k=(y,tuple(sorted(p)),tuple(W))
    if k not in BM:
        c=collections.Counter(pre+p); pp=pre+p+[g for g in W for _ in range(len(e.g[g])-c[g])]; e.p.stdin.write(f"-60 {e.S.index(y)} {len(pp)} {' '.join(map(str,pp))} 0 0.003 20000\n"); e.p.stdin.flush(); r=e.p.stdout.readline().split(); BM[k]=(r[0],r[2]) if r and r[0] in 'WL' else (None,None)
    return BM[k]
def need(x,ext,W=None):      # 참: 풀 조각을 IT 에 넣었거나 이미 풀림. 거짓: 이 길로는 안 됨(되돌아가 다른 답을 고른다)
    p=list(base.path(par,x))+ext; y=nw[ext[-1]][-1] if ext else e.S[B[x][0]]; our=bool(B[x][1])^(len(ext)%2==1); v=ask_(p,y)
    if v: return v==('W' if our else 'L') or not ext
    key=KY(x,ext); n=ST.get(key,0); zs=NR.setdefault(x,near(x)); k0=len(IT); W=[e.gi[w] for w in RW[key]] if key in RW else W
    if len(ext)>(12 if W else 9) or time.time()-t0>200: return False
    if our:
        kn=[z for z in zs if ask_(list(base.path(par,z))+ext,y)=='W']
        if not kn: n=max(n,1)
        sgk=bool(W and key not in RW and ST.get(key+'#',0)<1 and askB(p,y,W)[0]=='W')
        if len(ext)>1 and (sgk or (n<LIM and not (W and len(ext)<11)) or (not W and key in RS and RS[key][1]<=200 and n<LIM+(3 if RS[key][1]>6 else 1) and os.path.exists(f'lp/{RS[key][0]}.ck'))): IT.append([x,[nw[g] for g in ext],kn[:6],0 if sgk else n,W if sgk else None]); return True
        mv=moves(p,y); cd=[g for g in mv if askB(p+[g],nw[g][-1],W)[0]=='L'] if W else []
        for z in kn[:12]:
            for g in moves(list(base.path(par,z))+ext,y):
                if g in mv and g not in cd and ask_(list(base.path(par,z))+ext+[g],nw[g][-1])=='L': cd.append(g)
        for L_ in (cd,[g for g in mv if g not in cd]):
            c=[]
            for j,g in enumerate(L_):
                q=p+[g]; hs=moves(q,nw[g][-1]); r=[ask_(q+[h],nw[h][-1]) for h in hs]
                if 'L' not in r: c.append((sum(cst(KY(x,ext+[g,h]),W) for h,w in zip(hs,r) if w is None)+0.4*(j if L_ is cd else 0),g))
            for _,g in sorted(c)[:4 if len(ext)<3 else 2]:
                if need(x,ext+[g],W): return True
                del IT[k0:]
        return False
    for h in moves(p,y):
        if not need(x,ext+[h],W): del IT[k0:]; return False
    return True
for x in XS:
    k=len(IT); r=need(x,[]); top=ask_(list(base.path(par,x)),e.S[B[x][0]]) or (len(IT)==k and r and ask_(list(base.path(par,x)),e.S[B[x][0]],5)) or None
    print(x,' '.join(nw[g] for g in base.path(par,x))[-50:],f'작은 자리 {len(IT)-k}' if top or len(IT)>k else '길 없음',[' '.join(i[1]) for i in IT[k:]][:8],f'물음 {asked[0]} {time.time()-t0:.0f}초',flush=True)
seen={}; O=[]
for i in sorted(IT,key=lambda i:(i[3],len(i[1]))): O.append(i)
GD={}      # 밑그림(닮은 자리의 증명)을 여기서 한 번에 뽑아 둔다
for i in O[:int(os.environ.get('NIT','14'))]:
    x,ext,zs,n,W=i; i.pop(); g=[]; sg=None
    if W and n==0:
        p=list(base.path(par,x))+[e.gi[w] for w in ext]; BM.clear(); v,ID=askB(p,ext[-1][-1],W)
        if v:
            sg=f'{A}G{len(GD)}s'; GD[sg]=sg; e.p.stdin.write(f"-64 lp/{sg}.ck 1 {ID}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{sg}.all','w').write('\n'.join('/'.join(e.g[q]) for q in x_))
    for z in zs[:3]:
        k=(z,tuple(ext))
        if k not in GD:
            p=list(base.path(par,z))+[e.gi[w] for w in ext]; y=ext[-1][-1]; memo.pop((y,tuple(sorted(p))),None); v=ask_(p,y); ID=BI.get((y,tuple(sorted(p)))); GD[k]=None
            if v:
                f=f'{A}G{len(GD)}'; e.p.stdin.write(f"-64 lp/{f}.ck 1 {ID}\n"); e.p.stdin.flush(); e.p.stdout.readline(); open(f'lp/{f}.all','w').write('\n'.join('/'.join(e.g[q]) for q in x_)); GD[k]=f
        g.append(GD[k])
    i.append(g); sg and i.extend([sg,[nw[w] for w in W]])
print('밑그림',len(GD),f'{time.time()-t0:.0f}초',flush=True); json.dump([i for i in O if len(i)>4],open(f'lp/{A}.need','w'),ensure_ascii=False); e.p.kill()
