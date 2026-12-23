"""막은 판의 증명(이기는 쪽이 막은 글자로 안 감)을 온전한 a형으로 옮길 때 남는 숙제를 세고 짧게 풀어 본다. lift.py 증명이름 숙제마다초 총초 쓴단어들"""
import sys,time; sys.path[:0]=['.','lp','cross']; from hub6 import *; from naive import NM,G,W as WW,acc
name,T,TT,used=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4].split(','); base=set(NM+G); grp=[l.split() for l in open(name+'.grp')]; syl=open(name+'.syl').read().split(); Z=set(open('lp/zin.txt').read().split('\n')[1].split(','))
B={}; root=None
for l in open(name+'.cert'):
    a,b=l.split('|'); a=a.split(); i=int(a[0]); root=i if root is None else root; B[i]=(syl[int(a[1])],int(a[2]),[tuple(map(int,x.split(','))) for x in b.split()])
gi={w:i for i,g in enumerate(grp) for w in g}; C=Climb('./core','LIVE 300000;NOISE 3;SEED 1',tt=14); C.vb=0; t0=time.time()
def left(u,g): return [w for w in grp[g] if w not in u and w not in base]
memo={}; st=[(frozenset(used),B[root][0],root,())]; seen=set(); ob={}; n=0; stat=0
def ask(u,y,t):
    k=(u,y)
    if memo.get(k,'?')=='?': C.L.sett(t); memo[k]=C.L.ask2(NM+G+sorted(u),y)
    return memo[k]
while st:
    u,y,i,path=st.pop()
    if (u,y) in seen: continue
    seen.add((u,y)); n+=1; _,r,ks=B[i]; want='W' if r else 'L'
    if ask(u,y,.02)==want: stat+=1; continue
    if not ks: ob[(u,y,want)]=path; continue
    kd={g:c for g,c in ks}
    if r:
        g,c=ks[0]; w=[x for x in left(u,g) if x not in Z][0]; st.append((u|{w},w[-1],c,path+(w,)))
    else:
        for g in {gi[w] for w in WW if y in acc[w] and w not in u and w not in base}:
            ws=left(u,g); w=([x for x in ws if x not in Z] or ws)[0]; v=u|{w}
            if ask(v,w[-1],.02)=='W': continue
            if g in kd and w not in Z: st.append((v,w[-1],kd[g],path+(w,)))
            else: ob[(v,w[-1],'W')]=path+(w,)
print('자리',n,'온전한 판에서 바로 풀림',stat,'숙제',len(ob),'%.0f초'%(time.time()-t0),flush=True)
left_=list(ob)
while left_ and time.time()-t0<TT:
    nx=[]
    for k in left_:
        if time.time()-t0>TT: nx.append(k); continue
        r=ask(k[0],k[1],T)
        if r=='?': nx.append(k)
        elif r!=k[2]: print('!! 막은 판과 반대:',' '.join(ob[k]),'→',k[1],r)
    left_=nx; T*=2; print('  %.1f초씩: 남은 숙제 %d (%.0f초)'%(T/2,len(left_),time.time()-t0),flush=True)
print('  종류별',dict(collections.Counter(k[1]+k[2] for k in left_)),flush=True)
for k in left_[:0]: print('  남음',' '.join(ob[k]),'→',k[1],'원하는 값',k[2])
