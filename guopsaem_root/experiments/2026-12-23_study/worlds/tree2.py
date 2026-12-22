"""tree2.py key 'path' total outname leafsecs budget0 : as tree.py, but every B candidate gets a node budget (iterative deepening of the budget), candidates with unknown reduced value come last"""
import sys; A=sys.argv[:]; sys.argv=['kw.py','P2','','',A[3]]
import kw; from kw import *; from run1 import POS; from dumpq import save
key,ex,tot,out,ls,B0_=A[1],A[2].split(),float(A[3]),A[4],float(A[5]),int(A[6]); U0,y0=POS[key]; root=U0+ex; yr=ex[-1][-1] if ex else y0; T=time.time(); end=T+tot
def ch(V,y):
    seen=set(V); return [ws[0] for ws in ([w for w in ws if w not in seen] for k,ws in L.b.g if L.b.ix[y] in k[0]) if ws]
def ask(V,y,s): L.sett(s); return L.ask2(V,y)
def rb(): return int(L.last.split('rootbox ')[1].split()[0])
LASTGC[0]=10**9; fail={}; leaves=[]; NN=0; stop=[10**9]; RV={}; sur=[]
def over(): return time.time()>end or NN>=stop[-1]
def leaf(V,y,path):
    k=(frozenset(V),y)
    if fail.get(k,0)>=Q: return '?'
    r=ask(V,y,ls*LS); say('LEAF',r,' '.join(path[-14:])); leaves.append((r,path)); L.p.stdin.write('-2 1\n')
    if r=='?': fail[k]=Q
    return r
def Rv(V,w):
    k=(frozenset(V),w)
    if k not in RV: a=ask(V+['늠급',w],w[-1],.3); RV[k]=(a,rb() if a!='?' else 999)
    return RV[k]
def Bn(V,y,path):
    global NN
    k=(frozenset(V),y)
    if fail.get(k,0)>=Q or over(): return '?'
    NN+=1; r=ask(V,y,.25*TF)
    if r!='?': return r
    if '늠급' in V: return leaf(V,y,path)
    c=[]
    for w in ch(V,y):
        a=ask(V+[w],w[-1],.08*TF)
        if a=='L': return ask(V,y,1)
        if a=='?' and w!='늠급':
            v,s=Rv(V,w)
            if v!='W': c.append((v=='?',w[-1]!='꾼',s,int(L.last.split(' d ')[1].split()[0]) if v=='?' else 0,w))
    c.sort(); LOGN(path,y,'B',c)
    for x in c[:6]:
        w=x[-1]; stop.append(min(stop[-1],NN+Q)); a=An(V+[w],w[-1],path+[w]); stop.pop()
        if a=='L': return ask(V,y,1)
        if over(): break
    if not over() or NN-0>=0: fail[k]=Q if not over() else fail.get(k,0)
    return '?'
def LOGN(path,y,k,c): say('  '*len(path)+y,k,' '.join(str(x[-1]) for x in c)[:160])
def An(V,y,path):
    global NN
    k=(frozenset(V),y)
    if fail.get(k,0)>=Q or over(): return '?'
    NN+=1; r=ask(V,y,.25*TF)
    if r!='?': return r
    c=[]
    for w in ch(V,y):
        a=ask(V+[w],w[-1],.08*TF)
        if a=='L': return ask(V,y,1)
        if a=='?': c.append((w!='늠급',-hot.get(w,0),int(L.last.split(' p ')[1].split()[0]),w))
    c.sort(); LOGN(path,y,'A',c); ok=True
    for x in c:
        w=x[-1]; a=Bn(V+[w],w[-1],path+[w])
        if a=='L': say('A wins by',w,'after',' '.join(path)); sur.append(path+[w]); return ask(V,y,1)
        if a=='?': ok=False; hot[w]=hot.get(w,0)+1; break
    if ok: r=ask(V,y,3)
    if r=='?' and not over(): fail[k]=Q
    return r
hot={}
z=climb(L,root+['늠급'],S,5,.4,end); z=climb(L,root,S,5,.4,end); r='?'; Q=B0_; TF=1; LS=1
while r=='?' and time.time()<end:
    t0=time.time(); NN=0; r=Bn(root,yr,[]) if A[7]=='B' else An(root,yr,[]); say('== ROUND budget',Q,'→',r,'nodes',NN,'boxes',L.nb,'leaves',sum(x[0]!='?' for x in leaves),'/',len(leaves),'A-wins',len(sur)); Q=int(Q*2.5); LS*=1.5; f'{end-time.time():.0f}'
    if L.nb>200000: L.p.stdin.write('-2 1\n')
say('RESULT',r)
if r!='?':
    LOG=[(L.id(),yr,root,int(r=='W'))] if ask(root,yr,5)!='?' else []
    for i in range(len(ex)-1,-1,-1):
        z=ex[i-1][-1] if i else y0; V=U0+ex[:i]; a=ask(V,z,8); say('back',' '.join(ex[:i]) or 'root',z,a)
        if a!='?': LOG.append((L.id(),z,V,int(a=='W')))
    save(L,LOG,'c_'+out); say('cert','c_'+out,certw.check(F,[ws for _,ws in L.b.g],L.b.S,'c_'+out+'.cert',None,None,None,conv,LOG,WW))
