"""안 풀린 자리를 한 수씩 펼치며 파고든다. python3 tri/drill.py 첫단어들 '수순(띄어쓰기)' 총초 판(gad|real)"""
import sys,itertools,collections,time; sys.path[:0]=['.','cross','tri']; from hub6 import *; from clo import closure; from rf import du
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; keep=sys.argv[1].split(','); line=sys.argv[2].split(); T=float(sys.argv[3]); mode=sys.argv[4]; end=time.time()+T
if mode=='gad':
    st=[w for w in W if w not in M|{'꾼둑','둑슨'} and (w[0]!='면' or w[1:] in keep)]; val,A,R,G=closure(st,'면',99,{'꾼':'W','둑':'L'},ban='쩍'); D=[w for w in W if w not in A]
else: D=[w for w in W if w[0]=='면' and w[1:] not in keep]+['꾼둑','둑슨','슨몽']; A={w for w in W if w not in D}
A=set(A); C=Climb('./core','LIVE 300000',tt=8); C.vb=0; Wl=[w for w in W if w in A]; F=collections.defaultdict(list)
for w in Wl: F[w[0]].append(w)
def out(s,p): return [w for w in F[s]+(F[du(s)] if du(s)!=s else []) if w not in p]
memo={}; log=[]
def go(p,s,t,dep):
    """값 또는 ?; 자식마다 t초"""
    k=(s,frozenset(p)); 
    if k in memo: return memo[k]
    if time.time()>end: return '?'
    r=C.ask(D+list(p),s,t)
    if r=='?' and dep:
        ch=[]; 
        for w in out(s,set(p)):
            v=C.ask(D+list(p)+[w],w[-1],t/3)
            if v=='L': r='W'; break
            if v=='?': ch.append(w)
            if time.time()>end: return '?'
        else:
            if not ch: r='L'
            else:
                bad=False
                for w in ch:
                    v=go(list(p)+[w],w[-1],t,dep-1)
                    if v=='L': r='W'; break
                    if v=='?': bad=True
                else: r='?' if bad else 'L'
    if r!='?': memo[k]=r
    elif dep: log.append((len(p),' '.join(p),s))
    return r
t=1.0; t0=time.time(); y=line[-1][-1] if line else '면'
for dep in (1,2,3,4,5,6,7,8):
    log=[]; r=go(line,y,t,dep); print(f'깊이{dep} 물음당{t:.1f}초 → {y}를 받은 쪽 {r} ({time.time()-t0:.0f}초, 상자 {C.L.nb})',flush=True)
    if r!='?' or time.time()>end: break
    t*=1.5
for n,l,s in sorted(log,reverse=True)[:12]: print('  안 풀림:',l,'→',s)
