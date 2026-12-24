"""ev.py 이름 1 증명서 총초 묶음이름 바탕 : pnt.py가 부리는 일꾼. 표준입력으로 일(JSON)을 받아 자리 하나를 풀거나 펼친다. 푼 상자는 lp/묶음이름.bx/ 로 서로 나눈다"""
import sys,pickle,json
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; a_='if b in R or time.time()>te: continue'; assert a_ in s; s=s.replace(a_,'if b in R or time.time()>te or (mv is not None and dp==0 and b==rt): continue'); exec(s)
big=out; seed(); pf=parse(cert0); EXT=pf; ws=[w for w in ev('LIVEW','').split(',') if w]; cnt={g:len(pf.ws[g]) for g in {gi[w] for w in ws if w in pf.U}}; pre0=collections.Counter(pf.pre); pre0.subtract(cnt); pre0=list(pre0.elements()); C=Cores(pf,bytearray(len(pf.Y))); NS=len(Lib.Y); D0=f'lp/{big}.bx'; seen=set(); ln=0
def near():
    global ln
    if NR[0] is None or len(Lib.Y)-ln>3000: NR[0]=Near(EXT); NR[0].a.r='?'; ln=len(Lib.Y)
def pull():
    n0=len(Lib.Y); miss=0
    for f in sorted(os.listdir(D0)):
        if f in seen or not f.endswith('.pkl'): continue
        seen.add(f)
        if f.split('_')[1]==nm+'.pkl': continue
        L=pickle.load(open(f'{D0}/{f}','rb'))
        if any(not t and v not in Lib.key for _,_,_,kd in L for g,t,v in kd): miss+=1; seen.discard(f); continue # 근거가 아직 안 왔다: 다음에 다시
        ix=[]; new=[]
        for y,r,c,kd in L:
            h=hash((y,r,c)); i=Lib.key.get(h)
            if i is None: i=Lib.key[h]=len(Lib.Y); Lib.Y.append(y); Lib.R.append(r); Lib.CS.append(c); Lib.KD.append(None); new.append((i,kd))
            ix.append(i)
        for i,kd in new: Lib.KD[i]=tuple(v for g,t,q in kd for v in (g,ix[q] if t else Lib.key[q]))
    if len(Lib.Y)>n0: push(n0)
    if miss: P('미룬 파일',miss)
def give(q,roots):
    if not roots: return
    n0=len(Lib.Y); Lib.put(dump(q,roots,True,True)[0],True); n1=len(Lib.Y)
    if n1==n0: return
    push(n0); o=[]
    for i in range(n0,n1):
        k=Lib.KD[i]; o.append((Lib.Y[i],Lib.R[i],Lib.CS[i],[(k[z],1,k[z+1]-n0) if k[z+1]>=n0 else (k[z],0,hash((Lib.Y[k[z+1]],Lib.R[k[z+1]],Lib.CS[k[z+1]]))) for z in range(0,len(k),2)]))
    f=f'{D0}/{time.time_ns()}_{nm}'; pickle.dump(o,open(f+'.tmp','wb'),4); os.replace(f+'.tmp',f+'.pkl')
def cands(y,ids,k):
    near(); c=[]
    for b in NR[0].best(y,ids,k):
        D,pp=plan(NR[0].a,ids,b,None); bot=0 if D is None else len(D); c.append((bot+30*(holes(NR[0].a,ids,D,pp) if D else 0),b,D,pp))
    c.sort(key=lambda z:z[0]); return c
def cost(c,r): return min([z[0] for z in c if NR[0].a.R[z[1]]==r],default=400)
def solve(y,ids,e):
    te=time.time()+e['cap']; x=C.ask(0,y,ids,e['ask'])
    if x[0]!='?': give(pf,[(0,x[1])]); return x[0],[]
    c=cands(y,ids,e['nk'])
    for n,b,D,pp in c[:e['nt']]:
        if time.time()>te or n>e['mx']: break
        LAST[0]={}; x=repair(NR[0].a,None,min(te,time.time()+e['pt']),0,name='옮김'+'LW'[NR[0].a.R[b]],mv=ids,pl=(b,D,pp))
        if x and x[1]>=0: give(pf,[(x[1],x[2])]); return x[0],c
        if LAST[0]: give(NR[0].a,[(j,i) for _,j,i in LAST[0].values() if j>=0])
    return '?',c
def moves(y,ids):
    av=cap.copy(); [av.__setitem__(g,av[g]-1) for g in ids]
    return [g for g in range(NL) if av[g]>0 and y in src[g]]
print('@@'+json.dumps({'ready':nm}),flush=True)
for l in sys.stdin:
    q=json.loads(l); t=time.time(); pull(); a={'id':q['id'],'k':q['k']}
    if q['k']=='save': a['n']=tailsave(NS,q['name']); print('@@'+json.dumps(a),flush=True); continue
    path=[gi[w] for w in q['path']]; ids=pre0+path; y=B.ix[q['y']]
    try:
        if q['k']=='ask': x=C.ask(0,y,ids,q['sec']); a['r']=x[0]; x[0]!='?' and give(pf,[(0,x[1])])
        else:
            r,c=solve(y,ids,q['e']); a['r']=r
            if r=='?':
                kd=[]; ok=[]
                for g in moves(y,ids):
                    cy=B.ix[B.g[g][0][-1]]; ci=ids+[g]; x=C.ask(0,cy,ci,q['e'].get('kid',.4)); w=B.g[g][0]
                    if x[0]=='?': cc=cands(cy,ci,q['e'].get('ck',8)); kd.append([w,'?',cost(cc,1),cost(cc,0)])
                    else: ok.append((0,x[1])); kd.append([w,x[0],0,0])
                give(pf,ok); a['kids']=kd
    except Exception as ex: a['err']=repr(ex)[:300]; a['r']='?'; a.setdefault('kids',[])
    a['s']=round(time.time()-t,1); a['mem']=round(C.mem(),2); print('@@'+json.dumps(a),flush=True)
C.stop()
