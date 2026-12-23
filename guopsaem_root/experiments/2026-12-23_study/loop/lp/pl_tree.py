"""1단계 나무 뽑기: 꾼둑 두 단어가 쓰인 판(K2)의 풀이를 길잡이로 B의 답을 고르고, 문 입구(★)·온 판에서 풀이기가 바로 푸는 자리(0)까지 펼친다.
python3 lp/pl_tree.py 초 폭 '시작 단어들' ... ; 기억은 plan/memo.json"""
import sys,time,os,json; sys.path[:0]=['.','lp','cross']; from naive import W,acc; from eng import Eng,static
sys.setrecursionlimit(5000)
P='/tmp/claude-0/s/277957607726/scratchpad/plan/'; T=float(sys.argv[1]); WID=int(sys.argv[2]); T0=time.time()
class Out(Exception): pass
E=Eng([],'./lp/coreP2',tt=9,opts='LIVE 200000;NOISE 3;SEED 1',env=dict(PARNAME='plt%d'%os.getpid(),PARID='0',PARN='1',XMIN='8'))
mf=P+'memo.json'; M=json.load(open(mf)) if os.path.exists(mf) else {}
K2=['꾼둑','꾼둑꾼둑']; ex={}
for w in W:
    for x in acc[w]: ex.setdefault(x,[]).append(w)
grp=lambda w:(tuple(acc[w]),w[-1])
def q(tag,y,U,t):
    k=tag+y+' '.join(sorted(U)); r=M.get(k)
    if r and (r[0]!='?' or r[1]>=t): return r[0]
    if time.time()-T0>T: raise Out
    V=list(U)+(K2 if tag=='K' else []); v=static(V)[0].get(y)
    if not v:
        bad=[w for w in V if w not in E.gi]
        if any(w in E.sup.values() for w in bad): M[k]=['?',99]; return '?'
        E.sett(t); v=E.ask2(V,y)
    M[k]=[v,t]; return v
def moves(y,U):
    s=set(U); seen=set(); o=[]
    for w in ex.get(y,[]):
        if w not in s and grp(w) not in seen: seen.add(grp(w)); o.append(w)
    return o
KK={x for w in W if w[-1]=='꾼' for x in acc[w]}
INF=10**6
def gate(y,U): return next((w for w in ex.get(y,[]) if w[-1]=='꾼' and w not in U),None)
memo={}; FAIL={}
def B(y,U,b,d):
    """(비용, 잎 목록, 답). U: 순서 있는 튜플"""
    if q('R',y,U,.02)=='W': return 0,[],'='
    if b<1: return INF,[],None
    if y=='둑': return 1,[('둑',U)],'둑슨'
    g=gate(y,U)
    if g: return 1,[('꾼',U+(g,))],g
    if y in '꾼슨' or d<=0:
        if d<=0: FAIL[' '.join(U)]='깊이'
        return INF,[],None
    k=(y,frozenset(U))
    if k in memo and (memo[k][0]<=b or memo[k][3]>=b): return memo[k][:3] if memo[k][0]<=b else (INF,[],None)
    c=[]
    for w in moves(y,U):
        z=w[-1]
        if z in '둑몽' or gate(z,U): continue
        r=q('K',z,U+(w,),.05)
        if r=='?': r=q('K',z,U+(w,),.4)
        if r=='L': c.append((len(moves(z,U+(w,))),w))
    if not c: FAIL[' '.join(U)]=[(w,q('K',w[-1],U+(w,),.05)) for w in moves(y,U)]
    c.sort(); best=(INF,[],None)
    for n,w in c[:WID]:
        a=A(w[-1],U+(w,),min(b,best[0]-1),d)
        if a[0]<best[0]: best=(a[0],a[1],w)
        if best[0]==0: break
    memo[k]=best+(b,); return best
def A(z,U,b,d):
    if q('R',z,U,.02)=='L': return 0,[]
    if z=='슨': return 0,[]
    tot=0; L=[]; o=[]
    for w in moves(z,U):
        y=w[-1]; o.append((0 if y not in KK and y!='둑' else 1,w))
    o.sort(reverse=True)
    for _,w in o:
        r=B(w[-1],U+(w,),b-tot,d-1)
        if r[0]>=INF: return INF,[]
        tot+=r[0]; L+=r[1]
        if tot>b: return INF,[]
    return tot,L
def show(y,U,ind=0,d=99):
    r=memo.get((y,frozenset(U))); 
    if q('R',y,U,.02)=='W': return
    g=gate(y,U)
    if y=='둑': print(' '*ind+'★둑',' '.join(U)); return
    if g: print(' '*ind+'★꾼',' '.join(U),'|',g); return
    if not r: print(' '*ind+'??',' '.join(U)); return
    w=r[2]; print(' '*ind+'·',' '.join(U),'=>',w,'(잎',str(r[0])+')'); V=U+(w,)
    if q('R',w[-1],V,.02)=='L': return
    for x in moves(w[-1],V): show(x[-1],V+(x,),ind+1)
try:
    for s in sys.argv[3:]:
        U=tuple(s.split()); r=(INF,); 
        for b in (1,2,4,8,16,32,64,128,256):
            r=B(U[-1][-1],U,b,12)
            if r[0]<INF: break
        print('##',s,'잎',r[0],flush=True)
        if r[0]<INF:
            json.dump([[a,list(u)] for a,u in r[1]],open(P+'leaf_'+'_'.join(U)+'.json','w'),ensure_ascii=False)
            if r[0]<70: show(U[-1][-1],U)
        else: print('못 찾음, 상한',b); [print('  막힘',k,str(v)[:300]) for k,v in list(FAIL.items())[:12]]
except Out: print('시간',' 기억',len(M),'예산',b)
finally:
    E.p.kill(); E.p.wait(); json.dump(M,open(mf,'w'),ensure_ascii=False)
    try: os.remove('/dev/shm/plt%d.0'%os.getpid())
    except OSError: pass
