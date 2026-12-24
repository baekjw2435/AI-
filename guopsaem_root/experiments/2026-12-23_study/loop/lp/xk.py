"""xk.py 이름0 증명서 도는이름 바탕 총초 : 도는 climb19의 공유 묶음에 붙어, 막힌 자리(도는이름.stuck)에서 락을 받는 길의 '차례 고르기' 수순을 직접 물어 푼다.
락에서 이기는 길 A: 낙타사슴 슴뻑 뻑뻑 뻑하면 뒤 면=W / B: 낙타사슴 슴뻑 뻑하면 뒤 면=L / C: 락면 뒤 면=L"""
import sys,os,time
nm_,cert_,big_,base_,tt_=sys.argv[1:6]; sys.argv=['x',nm_,'1',cert_,tt_,big_,base_]; os.environ['LIVEW']=os.environ['WORD']
e_=open('lp/ev3.py').read(); exec(e_[:e_.index("print('@@'+json.dumps({'ready'")]); exec(e_[e_.index("def fresh():"):e_.index("for l in sys.stdin:")])
t0=time.time(); KEY=[('A',['낙타사슴','슴뻑','뻑뻑','뻑하면'],'W'),('B',['낙타사슴','슴뻑','뻑하면'],'L'),('C',['락면'],'L')]; SB={k[0] for k in []}; tried={}; tot=collections.Counter()
P('붙음',len(Lib.Y)); S=list(B.S)
def ask(y,path,sec):
    sync(); x=C.ask(0,B.ix[y],pre0+[gi[w] for w in path],sec)
    if x[0]!='?': give(pf,[(0,x[1])])
    return x[0]
def free_(path,ws):
    c=collections.Counter(gi[w] for w in path)+collections.Counter(pre0); c2=collections.Counter(gi[w] for w in ws); return all(c[g]+k<=len(B.g[g]) for g,k in c2.items())
while time.time()-t0<T:
    try: L=[l.split(' ',1) for l in open(f'lp/{big}.stuck').read().split('\n') if ' ' in l]
    except OSError: L=[]
    todo=[]
    for h,p in L:
        y,p=h[0],p.split(',')
        if y=='틀' and free_(p,['틀가락']): todo.append((y,h[1],p,p+['틀가락']))
        elif y=='락': todo.append((y,h[1],p,p))
        else:
            for w in B.W0[y] if hasattr(B,'W0') else []: pass
    todo=[z for z in todo if tried.get(tuple(z[2]),0)<3]; todo.sort(key=lambda z:(tried.get(tuple(z[2]),0),-len(z[2])))
    if not todo: time.sleep(10); continue
    y,want,p,q=todo[0]; k=tried[tuple(p)]=tried.get(tuple(p),0)+1; sec=[12,30,60][k-1]; t=time.time(); o=[]; r=ask('락',q,.5)
    if r=='?':
        for nm1,ws,v in KEY:
            if not free_(q,ws): continue
            r1=ask('면',q+ws,sec); o.append(f'{nm1}{r1}{time.time()-t:.0f}')
            if r1==v: r=ask('락',q,5); break
    r2='-'
    if y=='틀': r2=ask('틀',p,15 if r=='W' else 1)
    tot[y,r,r2]+=1; P(y,len(p),' '.join(p[-3:]),'락',r,o,'처음 자리',r2,'바람',want,f'{time.time()-t:.0f}초',dict(tot)); fresh()
C.stop()
