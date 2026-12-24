"""ev.py 이름 1 증명서 총초 묶음이름 바탕 : pnt.py가 부리는 일꾼. 표준입력으로 일(JSON)을 받아 자리 하나를 풀거나 펼친다. 푼 상자는 공유 메모리의 묶음 하나에 함께 쌓는다(libload.py가 먼저 올린다)"""
import sys,pickle,json,zlib
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; a_='if b in R or time.time()>te: continue'; assert a_ in s; s=s.replace(a_,'if b in R or time.time()>te or (mv is not None and dp==0 and b==rt): continue'); exec(s)
big=out; pf=parse(cert0); EXT=pf; OFF=len(pf.Y); ws=[w for w in ev('LIVEW','').split(',') if w]; cnt={g:len(pf.ws[g]) for g in {gi[w] for w in ws if w in pf.U}}; pre0=collections.Counter(pf.pre); pre0.subtract(cnt); pre0=list(pre0.elements())
import fcntl
def mo(p): fd=os.open(p,os.O_RDWR); m=mmap.mmap(fd,0); os.close(fd); return m
class One(Cores): # 풀이기 하나. 묶음은 모든 일꾼이 함께 쓰는 공유 메모리
    def __init__(s):
        for f in glob.glob(f'/dev/shm/{nm}.*'): os.remove(f)
        os.symlink(f'/dev/shm/{big}.lib',f'/dev/shm/{nm}.1'); s.m=mo(f'/dev/shm/{big}.lib'); s.E=[Eng(u0,ev('EXEP','./lp/coreP6n'),tt=int(ev('TT','8')),opts=f'LIVE {LIVE};NOISE {3+2*int(nm[-1])};SEED {int(nm[-1])+1}',env=dict(PARNAME=nm,PARID='0',PARN='2',XMIN='1000000000',LIBU=ev('LIBU','2'),KB2=ev('KB2','64')))]; s.B=s.E[0]
class KV: # 근거도 공유 메모리에서 바로 읽는다
    def __init__(s,m): s.m=m; s.o=Ar('Q')
    def __len__(s): return len(s.o)
    def __getitem__(s,i): o=s.o[i]; n=struct.unpack_from('<I',s.m,o)[0]; return struct.unpack_from('<%dI'%n,s.m,o+4)
class Ar(array.array): # 풀이기가 다른 일꾼의 새 상자를 먼저 보고 번호를 알려 줄 수 있다. 모르는 번호면 묶음을 다시 읽고 찾는다
    def __getitem__(s,i):
        try: return array.array.__getitem__(s,i)
        except IndexError: sync(); return array.array.__getitem__(s,i)
C=One(); KM=mo(f'/dev/shm/{big}.kdl'); LK=open(f'/dev/shm/{big}.lock','a'); Lib.Y=Ar('H'); Lib.R=Ar('B'); Lib.CS=Csv(C.m); Lib.CS.o=Ar('Q'); Lib.CS.n=Ar('I'); Lib.KD=KV(KM); Lib.key={}; CUR=[0,8]; NS=None
def sync():
    m=C.m; e=64+4*struct.unpack('<Q',m[0:8])[0]; o=CUR[0] or 64; q=CUR[1]; H=struct.Struct('<3I')
    while o<e:
        i,yr,n=H.unpack_from(m,o); o+=12
        if i>=OFF:
            assert i-OFF==len(Lib.Y); y=yr&0xffff; r=yr>>16&1; h=hash((y,r,m[o:o+4*n])); Lib.key.setdefault(h,i-OFF); Lib.Y.append(y); Lib.R.append(r); Lib.CS.add(o,4*n); Lib.KD.o.append(q); q+=4+4*struct.unpack_from('<I',KM,q)[0]
        o+=4*n
    CUR[:]=[o,q]
sync(); NS=len(Lib.Y); ln=0
class By:
    def __init__(s,a): s.a=a
    def __getitem__(s,y): return np.concatenate([np.flatnonzero(s.a==y)]).tolist()
def near():
    global ln
    if NR[0] is None or len(Lib.Y)-ln>2000:
        n=object.__new__(Near); a=Proof(); n.a=a; k=len(Lib.Y); a.Y=Cat(pf.Y,Lib.Y); a.R=Cat(pf.R,Lib.R); a.CS=Cat(pf.CS,Lib.CS); a.KD=KDV(pf.KD,OFF); a.r='?'; n.by=By(np.concatenate([np.array(pf.Y,dtype=np.uint16),np.array(Lib.Y,dtype=np.uint16)])); n.c={}; NR[0]=n; ln=k
def pull(): sync()
def give(q,roots):
    if not roots: return
    rows=dump(q,roots,True,True)[0]; fcntl.flock(LK,fcntl.LOCK_EX)
    try:
        sync(); n0=len(Lib.Y); ix={}; new=[]; ds=[]
        for x,(y,r,cs,kd) in rows.items():
            h=hash((y,r,cs)); i=Lib.key.get(h)
            if i is None: i=Lib.key[h]=n0+len(new); new.append((y,r,cs,kd)); ds.append(DSX.get(x,0) if ev('FIX') else 0)
            ix[x]=i
        if not new: return
        f=lambda k: ix[k] if k in ix else (k>>3)-OFF
        z=[]; b=[]
        for t,(y,r,cs,kd) in enumerate(new): v=[w for g,k in kd for w in (g,f(k))]; z.append(struct.pack('<%dI'%(len(v)+1),len(v),*v)); b.append(struct.pack('<3I',OFF+n0+t,y|(r|LEAF(kd)|ds[t]<<4)<<16,len(cs)//4)); b.append(cs)
        d=b''.join(z); q0=struct.unpack('<Q',KM[0:8])[0]; assert q0==CUR[1] and q0+len(d)<len(KM); KM[q0:q0+len(d)]=d; KM[0:8]=struct.pack('<Q',q0+len(d))
        d=b''.join(b); o=64+4*struct.unpack('<Q',C.m[0:8])[0]; assert o+len(d)<=LCAP; C.m[o:o+len(d)]=d; C.m[0:8]=struct.pack('<Q',(o+len(d)-64)//4); sync()
    finally: fcntl.flock(LK,fcntl.LOCK_UN)
def cands(y,ids,k):
    near(); c=[]
    for b in NR[0].best(y,ids,k):
        D,pp=plan(NR[0].a,ids,b,None); bot=0 if D is None else len(D); c.append((bot+30*(holes(NR[0].a,ids,D,pp) if D else 0),b,D,pp))
    c.sort(key=lambda z:z[0]); return c
def cost(c,r): return min([z[0] for z in c if NR[0].a.R[z[1]]==r],default=400)
def front(a,D,pp,R):
    """본뜬 증명에서 아래가 다 풀렸는데도 못 푼 상자들 = 이 증명이 걸린 자리"""
    s=set(D); return [b for b in D if b not in R and all(x not in s or pp.get(x) is None or x in R for x in a.KD[b][1::2])]
def lite(a,b0,D,pp,ids,te,sec=.2):
    """본뜬 증명을 아래부터 짧게 묻기만 한다. 걸리면 붙잡지 않고 걸린 상자들을 돌려준다 (답,번호,푼 것,걸린 것)"""
    S=set(D); par=collections.defaultdict(list); need={}; R={}; H={}; up=set()
    for b in D: k={x for x in a.KD[b][1::2] if x in S and pp.get(x) is not None}; need[b]=len(k); [par[x].append(b) for x in k]
    rd=collections.deque(b for b in D if need[b]==0)
    def go(b,t):
        if len(pp[b])>60: return
        r,i=C.ask(0,a.Y[b],ids+list(pp[b]),t)
        if r=='?': H[b]=H.get(b,0)+t; return
        H.pop(b,None); R[b]=(r,0,i)
        for q in par[b]:
            need[q]-=1
            if need[q]==0 and q not in R: rd.append(q)
    n=0
    while time.time()<te and b0 not in R:
        if rd:
            b=rd.popleft()
            if b not in R: go(b,sec)
            continue
        u=[q for b in list(H) for q in par[b] if q not in R and q not in H and (q,need[q]) not in up][:12] if n<16 else [] # 걸린 상자의 위쪽을 바로 물어 본다
        if u: n+=1; q=u[0]; up.add((q,need[q])); go(q,sec); H.pop(q,None) if need[q] else 0; continue
        break
    if b0 in R: return R[b0][0],R[b0][2],R,[]
    return '?',None,R,[b for b in H if b not in R and any(q not in R for q in par[b])]
def solve(y,ids,e):
    te=time.time()+e['cap']; alts=[]; x=C.ask(0,y,ids,e['ask'])
    if x[0]!='?': give(pf,[(0,x[1])]); return x[0],[],alts
    c=cands(y,ids,e['nk']); a=NR[0].a; w=e.get('want'); k=w=='W'
    t=([z for z in c if bool(a.R[z[1]])==k][:e['nt']]+[z for z in c if bool(a.R[z[1]])!=k][:e['no']]) if w else c[:e['nt']+e['no']]
    for n,b,D,pp in t:
        if time.time()>te or n>e['mx']: continue
        r,i,R,H=lite(a,b,D,pp,ids,min(te,time.time()+e['pt']))
        if r!='?': give(pf,[(0,i)]); return r,c,alts
        if R: give(a,[(j,i) for _,j,i in R.values()])
        if H and len(H)<=e.get('hm',12) and b not in H: alts.append(['LW'[a.R[b]],len(D)-len(R),[[SL[a.Y[z]],[B.g[g][0] for g in pp[z]],'LW'[a.R[z]]] for z in H]])
    return '?',c,alts
def moves(y,ids):
    av=cap.copy(); [av.__setitem__(g,av[g]-1) for g in ids]
    return [g for g in range(NL) if av[g]>0 and y in src[g]]
print('@@'+json.dumps({'ready':nm}),flush=True)
def fresh(): # 풀이기는 오래 돌면 메모리가 붇는다. 모음은 함께 쓰므로 새로 띄워도 잃는 것이 없다
    global C
    if C.mem()>float(ev('REM','1.9')): t=time.time(); C.E[0].p.kill(); C.E[0].p.wait(); C=One(); C.ask(0,0,pre0,.1); P('풀이기 새로 띄움',f'{time.time()-t:.0f}초')
for l in sys.stdin:
    q=json.loads(l); t=time.time(); pull(); a={'id':q['id'],'k':q['k']}
    if q['k']=='save': a['n']=tailsave(NS,q['name']); print('@@'+json.dumps(a),flush=True); continue
    path=[gi[w] for w in q['path']]; ids=pre0+path; y=B.ix[q['y']]
    try:
        if q['k']=='ask': x=C.ask(0,y,ids,q['sec']); a['r']=x[0]; x[0]!='?' and give(pf,[(0,x[1])])
        else:
            r,c,al=solve(y,ids,q['e']); a['r']=r; a['alts']=al; a['s1']=round(time.time()-t,1)
            if r=='?':
                kd=[]; ok=[]
                for g in moves(y,ids):
                    cy=B.ix[B.g[g][0][-1]]; ci=ids+[g]; x=C.ask(0,cy,ci,q['e'].get('kid',.4)); w=B.g[g][0]
                    if x[0]=='?': cc=cands(cy,ci,q['e'].get('ck',8)); kd.append([w,'?',cost(cc,1),cost(cc,0)])
                    else: ok.append((0,x[1])); kd.append([w,x[0],0,0])
                give(pf,ok); a['kids']=kd
    except Exception as ex: a['err']=repr(ex)[:300]; __import__('traceback').print_exc(); a['r']='?'; a.setdefault('kids',[])
    a['s']=round(time.time()-t,1); a['mem']=round(C.mem(),2); print('@@'+json.dumps(a),flush=True)
    fresh()
C.stop()
