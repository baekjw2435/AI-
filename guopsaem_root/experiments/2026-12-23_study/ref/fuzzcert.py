# tries to make cert.check accept a FALSE box. truth = exhaustive raw-rule search on count vectors
import random,sys,time,itertools,collections,types
sys.dont_write_bytecode=True
from facts2 import conv
SEED=int(sys.argv[1]); T=float(sys.argv[2]); MUT=sys.argv[3] if len(sys.argv)>3 else ''
srcs=open('cert.py').read()
MUTS={'hi1':(" or hi[L[0]]!=1",""),'lo1':(" or lo[L[0]]!=1",""),'conv':("set(src[g])&R=={z}]; D=[g for g in inn[z] if hi[g] and not dead[g] and set(src[g])&R not in (set(),{z})]","z in src[g]]; D=[g for g in inn[z] if hi[g] and not dead[g] and z not in src[g] and set(src[g])&R]"),
 'cnt':("d=sum(hi[g] for g in D)","d=len(D)"),'cury':("if d==0: mk[y]=1","if d<=1: mk[y]=1"),'clo':("elif any(lo[g]>=1 and mk","elif any(hi[g]>=1 and mk"),'ub':("if l<a or (b>=0 and u>b): return False","if l<a: return False"),'lb':("if l<a or (b>=0 and u>b): return False","if (b>=0 and u>b): return False"),
 'srcR':("set(src[g])&R not in (set(),{z})]","z not in src[g] and set(src[g])&R]"),'res':("if cy!=to[g] or cr==res","if cy!=to[g]"),'self':("(max(lo[h],1)-1,hi[h]-1) if h==g else (lo[h],hi[h])","(lo[h],hi[h])"),
 'mk':("if mk[z] and z!=y: continue","pass"),'dead2':("all(hi[g]==0 or dead[g] or (g in k and","all(hi[g]==0 or dead[g] or lo[g]==0 or (g in k and"),'y in src':("any(lo[g]>=1 and y in src[g] and inside","any(lo[g]>=1 and inside")}
if MUT: a,b=MUTS[MUT]; assert srcs.count(a)>=1,MUT; srcs=srcs.replace(a,b)
cert=types.ModuleType('certx'); exec(compile(srcs,'certx','exec'),cert.__dict__)
class One(dict):
    only=None
    def items(s): return [(s.only,s[s.only])]
CURB=None; cert.load=lambda p:(0,CURB)
rng=random.Random(SEED); t0=time.time(); st=collections.Counter(); how=collections.Counter()
BASE=[['름','늠'],['려','여'],['녀','여'],['락','낙'],['리','이','니'],['가'],['마'],['바'],['다']]
while time.time()-t0<T:
    sy=[]; 
    for b in rng.sample(BASE,rng.randint(1,4)): sy+=b
    sy=sy[:6]; ws=set(); M='abcdef'
    for _ in range(rng.randint(2,8)): ws.add(rng.choice(sy)+rng.choice(M)+rng.choice(sy))
    for x in sy:
        if rng.random()<.6: ws.add(x+rng.choice(M)+x)
        if rng.random()<.15: ws.add(x+rng.choice(M)+x)
    W=sorted(ws); rng.shuffle(W); W=W[:11]; syl=sorted({w[-1] for w in W}|{rng.choice(sy)}); ix={s:i for i,s in enumerate(syl)}
    gm=collections.OrderedDict()
    for w in W:
        s=tuple(i for i,x in enumerate(syl) if w[0] in (x,conv(x)))
        if s: gm.setdefault((s,ix[w[-1]]),[]).append(w)
    if not gm: continue
    keys=list(gm); G=[gm[k] for k in keys]; E=len(G); cap=[len(x) for x in G]; out=[[g for g in range(E) if s in keys[g][0]] for s in range(len(syl))]
    memo={}
    def val(y,f):
        k=(y,f)
        if k in memo: return memo[k]
        r=0
        for g in out[y]:
            if f[g] and not val(keys[g][1],f[:g]+(f[g]-1,)+f[g+1:]): r=1; break
        memo[k]=r; return r
    CURB=One(); nid=[1]
    def tryb(y,res,c,kids,queries=[]):
        CURB[0]=(y,res,c,kids); CURB.only=0
        try: _,s=cert.check(W,G,syl,'',None,None,None,conv,queries)
        except (AssertionError,KeyError): return None
        return list(s)[0]
    def truth(y,lo,hi):
        R=[range(a,b+1) for a,b in zip(lo,hi)]; n=1
        for r in R: n*=len(r)
        if n>400: S=[tuple(rng.choice(r) for r in R) for _ in range(300)]
        else: S=itertools.product(*R)
        return {val(y,tuple(f)) for f in S}
    pool=[]
    def cons(lo,hi):
        c={}
        for g in range(E):
            if lo[g]>0 or hi[g]<cap[g] or rng.random()<.1: c[g]=(lo[g], -1 if hi[g]==cap[g] else hi[g])
        return c
    def kidsfor(y,res,lo,hi):
        k=[]
        for g in out[y]:
            cc=[b for b in pool if b[1]==keys[g][1] and (b[2]!=res or MUT=='res')]
            l2=[max(l,1)-1 if h==g else l for h,l in enumerate(lo)]; h2=[u-1 if h==g else u for h,u in enumerate(hi)]
            good=[b for b in cc if all(a<=x for a,x in zip(b[3],l2)) and all(a>=x for a,x in zip(b[4],h2))]
            if good and rng.random()<.97: k.append((g,rng.choice(good)[0]))
            elif cc and rng.random()<.7: k.append((g,rng.choice(cc)[0]))
        if rng.random()<.1:
            g=rng.randrange(E); cc=[b for b in pool if b[1]==keys[g][1] and b[2]!=res]
            if cc and g not in out[y]: k.append((g,rng.choice(cc)[0]))
        return k
    def attempt(y,res,lo,hi):
        c=cons(lo,hi); k=kidsfor(y,res,lo,hi); st['claims']+=1; h=tryb(y,res,c,k); tr=truth(y,lo,hi); 
        if tr!={res}: st['false claims']+=1
        if h is None: return False
        st['accepted']+=1; how[h]+=1
        if tr!={res}:
            print('FALSE BOX ACCEPTED',MUT,h,W,[(g,keys[g],G[g]) for g in range(E)],'syl',syl,'y',syl[y],'res',res,'box',c,'kids',[(g,CURB[b]) for g,b in k],flush=True); st['FALSE']+=1
            if MUT: print(MUT,'found after %.1fs'%(time.time()-t0),dict(st)); sys.exit()
            return False
        i=nid[0]; nid[0]+=1; CURB[i]=(y,res,c,k); pool.append((i,y,res,tuple(lo),tuple(hi)))
        # query membership
        if rng.random()<.2:
            u=[rng.choice(W) for _ in range(rng.randint(0,3))]; s=rng.choice(syl) if rng.random()<.3 else syl[y]; q=[(0,s,u,rng.choice([res,res,1-res]))]
            if tryb(y,res,c,k,q):
                st['query ok']+=1; gi={w:g for g,x in enumerate(G) for w in x}; f=cap[:]
                for w in u: f[gi[w]]-=1
                if len(set(u))!=len(u) or val(ix[s],tuple(f))!=q[0][3]: st['FALSE QUERY']+=1; print('FALSE QUERY',W,q)
        return True
    st['games']+=1
    # random boxes, then grow from single states bottom-up, then climb to the acceptance border
    states=[tuple(rng.randint(0,c) if rng.random()<.5 else c for c in cap) for _ in range(6)]
    for f0 in sorted(set(states),key=sum):
        chain=[(rng.randrange(len(syl)),f0)]; y,f=chain[0]
        for _ in range(4):
            mv=[g for g in out[y] if f[g]]
            if not mv: break
            g=rng.choice(mv); f=f[:g]+(f[g]-1,)+f[g+1:]; y=keys[g][1]; chain.append((y,f))
        for y,f in reversed(chain):
            lo=list(f);hi=list(f); r=val(y,f); attempt(y,1-r,lo,hi)
            if not attempt(y,r,lo,hi) : 
                # give it all children first
                for g in out[y]:
                    if f[g]: f2=f[:g]+(f[g]-1,)+f[g+1:]; attempt(keys[g][1],val(keys[g][1],f2),list(f2),list(f2))
                attempt(y,r,lo,hi)
            order=[(g,d) for g in range(E) for d in (-1,1)]; rng.shuffle(order)
            for g,d in order:
                while True:
                    l2=lo[:];h2=hi[:]
                    if d<0: l2[g]-=1
                    else: h2[g]+=1
                    if l2[g]<0 or h2[g]>cap[g] or not attempt(y,r,l2,h2): break
                    lo,hi=l2,h2
    for _ in range(25):
        lo=[];hi=[]
        for c in cap:
            a,b=sorted((rng.randint(0,c),rng.randint(0,c)))
            if rng.random()<.4: a,b=0,c
            lo.append(a);hi.append(b)
        attempt(rng.randrange(len(syl)),rng.randint(0,1),lo,hi)
print(MUT or 'original',dict(st),'accepted by rule',dict(how))
