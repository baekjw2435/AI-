"""Phase-0 proof search with exact hand rules for the cluster {면,름,쩍,(벚,잎)}.  Leaves = box14 answers on plain boards (certified afterwards)."""
from pos import *; from dumpq import save
import json
sys.setrecursionlimit(20000)
which,tot=sys.argv[1],float(sys.argv[2]); L=start(1,'1 5 1 1',exe='./box14',tt=16); T=time.time(); LOG={}; TREE={}; st=collections.Counter()
def v(U,y,t):
    U=sorted(set(U)); k=(tuple(U),y)
    if k in LOG: return LOG[k][3]
    L.sett(t); r=L.ask2(REM2+U,y); st['ask']+=1
    if r!='?': LOG[k]=(L.id(),y,REM2+U,r,supp())
    return r
def supp():
    p=L.last.split(' :'); return len([a for a in p[1].split() if int(a.split(',')[1])>0]) if len(p)>1 else 0
def sp(U,y): return LOG[(tuple(sorted(set(U))),y)][4]
if which=='P3': u,s=P['P3']; REM2=REM; base=u; y0=s; CL='면름쩍'; RED=['늠급','늠쩍','쩍쩍','쩍하면']; PH=['면사포구름','늠급','늠쩍','쩍쩍','쩍하면']
else: u,s=P['P2']; REM2=REM; base=u+'급수꾼 꾼둑 둑슨 슨몽 몽고주름 늠균'.split(); y0='균'; CL='면름쩍'; RED=['늠쩍','쩍쩍','쩍하면']; PH=['면벚','벚꽃잎','잎덧거름','늠쩍','쩍쩍','쩍하면']
def rule(U,y,t):
    """exact value in phase 0 for y in the cluster, '?' if a leaf is open"""
    U=list(U); q=lambda ex,z: v(U+ex,z,t); no={'W':'L','L':'W','?':'?'}
    if which=='P3':
        if y=='름':
            a=q(RED,'급')
            if a=='L': return 'W'
            b=q(PH,'급'); g='?' if b=='W' else q(['늠쩍','쩍하면','면사포구름','늠급'],'급')
            if b=='W' or g=='L': return 'L' if a=='W' else '?'
            return 'W' if g=='W' and b=='L' else '?'
        if y=='면': return q(['면사포구름','늠급'],'급')
        if y=='쩍': return no[q(['쩍하면','면사포구름','늠급'],'급')]
    else:
        if y=='름': return 'L'
        if y=='면': return 'W'
        if y=='쩍': return q(['쩍쩍','쩍하면','면벚','벚꽃잎'],'잎')
def viaOG(U,t):  # P2: 잎덧거름 from 잎: value for the mover
    a=v(list(U)+['잎덧거름','늠쩍','쩍하면','면벚','벚꽃잎'],'잎',t); b=v(list(U)+['잎덧거름','늠쩍','쩍쩍','쩍하면','면벚','벚꽃잎'],'잎',t)
    if a=='L' or b=='W': return 'W'
    return 'L' if a=='W' and b=='L' else '?'
def moves(U,y):
    us=set(U)|set(REM2); seen={}
    for w in F:
        if w[0] in (y,conv(y)) and w not in us: seen.setdefault(w[-1],w)   # words with same first/last role are interchangeable
    return list(seen.values())
memo={}; fail={}; blk=collections.Counter()
def prove(U,y,want,d,q):
    """U frozenset, phase 0 (no cluster word used)."""
    k=(U,y)
    if k in memo: return memo[k]==want
    if time.time()-T>tot or fail.get((k,want))==q: return False
    st['node']+=1; r='?'
    if st['node']%200==0: print('  %.0fs'%(time.time()-T),dict(st),'known',len(memo),'depth',d,'boxes',L.nb,blk.most_common(5),flush=True)
    if y in CL: r=rule(U,y,max(1,q)); tag=('rule',)
    else: r=v(U,y,q); tag=('leaf',)
    if r!='?': memo[k]=r; TREE[k]=(r,)+tag; return r==want
    if y in CL or d>30: fail[(k,want)]=q; blk[y]+=1; return False
    ms=moves(U,y); c=[]
    for w in ms:
        if which!='P3' and w=='잎덧거름':
            x=viaOG(U,max(1,q))
            if want=='W' and x=='W': memo[k]='W'; TREE[k]=('W','og'); return True
            if want=='L':
                if x=='W': memo[k]='W'; TREE[k]=('W','og'); return False
                if x=='?': fail[(k,want)]=q; blk['og']+=1; return False
            continue
        r=v(list(U)+[w]+RED,w[-1],0.5); s_=sp(list(U)+[w]+RED,w[-1]) if r!='?' else 999
        c.append(({'L':0,'?':1,'W':2}[r] if want=='W' else 0,(0 if w[-1] in CL else 1),s_,w))
    c.sort()
    if want=='W':
        for a,_,_,w in c[:6]:
            if a==2: break
            if prove(U|{w},w[-1],'L',d+1,q): memo[k]='W'; TREE[k]=('W','move',w); return True
    else:
        ok=True
        for a,_,_,w in c:
            if not prove(U|{w},w[-1],'W',d+1,q): ok=False; break
        if ok: memo[k]='L'; TREE[k]=('L','all'); return True
    fail[(k,want)]=q; blk[y]+=1; return False
q=0.1; root=(frozenset(base),y0)
while time.time()-T<tot:
    ok=prove(root[0],y0,'W',0,q); print('%.0fs'%(time.time()-T),which,'q',q,ok,dict(st),'boxes',L.nb,'stuck',blk.most_common(8),flush=True); blk.clear()
    if root in memo: break
    q*=2
if root in memo:
    print('ROOT',which,memo[root]); 
    json.dump([[sorted(k[0]),k[1],list(t)] for k,t in TREE.items()],open('tree'+which+'.json','w'),ensure_ascii=False)
    LG=[(a,b,c,int(d=='W')) for a,b,c,d,_ in LOG.values()]; save(L,LG,'cl'+which); print('saved',len(LG),len(TREE))
