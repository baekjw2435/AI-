"""아무 끝말잇기 사전에서 이미 둔 수순 뒤의 판을 푼다.
쓰는 법: python3 -I anydict.py --dict 파일1 [파일2 ..] [--secs 60] --moves 단어1 단어2 ..
사전 파일: 한 줄에 "받은 글자 : 낼 수 있는 단어, 단어, .." (두음법칙 같은 잇기 규칙이 이 안에 들어 있다)
답: 마지막 단어를 낸 쪽이 이기는지 지는지. "확실"은 전체 사전에서 끝까지 푼 답, "어림"은 어려운 글자만 남긴 줄인 판의 답이라 그대로 믿으면 안 된다."""
import sys,os,subprocess,time,collections,argparse,hashlib,tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
def read(paths):
    T=collections.OrderedDict()
    for p in paths:
        for l in open(p,encoding='utf-8-sig'):
            if ':' not in l: continue
            a,b=l.split(':',1); L=T.setdefault(a.strip(),[]); L+=[x.strip() for x in b.split(',') if x.strip() and x.strip() not in set(L)]
    return T
class Dict:
    def __init__(s,T):
        s.T=T; s.al={w for v in T.values() for w in v}; s.SY=sorted(set(T)|{w[-1] for w in s.al}); s.I={c:i for i,c in enumerate(s.SY)}; s.H={k:sorted({w[0] for w in T.get(k,[])}) for k in s.SY}
        s.G=collections.defaultdict(list); [s.G[w[0],w[-1]].append(w) for w in sorted(s.al)]; s.TY=sorted(s.G); s.HD=sorted({w[0] for w in s.al}); s.HI={c:i for i,c in enumerate(s.HD)}
        by=collections.defaultdict(set); [by[w[0]].add(w) for w in s.al]; s.odd=[k for k in T if set(T[k])!=set().union(*(by[h] for h in s.H[k]))]   # 첫 글자가 같은데 어떤 단어만 못 내는 글자
    def board(s,used=()): # 이미 쓴 단어를 뺀 판. 쓴 단어를 계산기 안에서 두게 하면 미리 정해 둔 승패가 어긋날 수 있어 꼭 빼고 넣는다
        u=set(used); n={k:sum(w not in u for w in v) for k,v in s.G.items()}; K=[k for k in s.TY if n[k]]
        return f"{len(s.SY)} {len(s.HD)} {len(K)}\n"+'\n'.join(f"{len(s.H[c])} {' '.join(str(s.HI[h]) for h in s.H[c])}" for c in s.SY)+'\n'+'\n'.join(f"{s.HI[a]} {s.I[b]} {n[a,b]}" for a,b in K)+'\n'
    def task(s,y): return f"{s.I[y]}:"
def build(name):
    src=os.path.join(HERE,name+'.cpp'); d=os.path.join(tempfile.gettempdir(),'anydict_bin'); os.makedirs(d,exist_ok=True); exe=os.path.join(d,name+'_'+hashlib.sha256(open(src,'rb').read()).hexdigest()[:12])
    if not os.path.exists(exe): subprocess.run(['g++','-O3','-march=native','-std=c++17','-pthread','-o',exe+'.t',src],check=True,stderr=subprocess.DEVNULL); os.replace(exe+'.t',exe)
    return exe
def ask(exe,board,tasks,*args,**env): # 답: 과제마다 W(받은 쪽 승) L ?
    q=subprocess.run(['bash','-c','ulimit -s unlimited 2>/dev/null; exec "$@"','x',exe,board,*map(str,args),*tasks],capture_output=True,text=True,env=dict(os.environ,**env)); r={}
    for l in q.stdout.splitlines():
        z=l.split()
        if len(z)>1 and ':' in z[0] and z[1] in('W','L','?'): r[z[0]]=z[1]
    if not r: raise SystemExit(f'계산기가 답하지 않음: {q.returncode} {q.stderr[-300:]}')
    return r
class Eng: # 512글자까지 되는 상자 계산기
    def __init__(s,W,H,sec):
        s.W=sorted(set(W)); L=sorted({w[-1] for w in s.W}|set(H)); st={w[0] for w in s.W}; k={}; s.rep={c:k.setdefault(tuple(sorted(set(H.get(c,[c]))&st)),c) for c in L}; s.hd={s.rep[c]:set(H.get(c,[c]))&st for c in L}; s.SL=sorted(set(s.rep.values())); s.ix={c:s.SL.index(s.rep[c]) for c in L}; g={}
        for w in s.W: g.setdefault((w[0],s.rep[w[-1]]),[]).append(w)
        s.G=[v for v in g.values() if any(v[0][0] in s.hd[y] for y in s.SL)]; src=[[s.ix[y] for y in s.SL if v[0][0] in s.hd[y]] for v in s.G]; s.n=len(s.SL)
        s.inp=f'{len(s.SL)} {len(s.G)}\n'+''.join(f"{len(src[i])} {' '.join(map(str,src[i]))} {s.ix[v[0][-1]]} {len(v)} {len(v)}\n" for i,v in enumerate(s.G)); s.sec=sec
    def ask(s,y): r=subprocess.run([build('coreW'),str(s.sec),'4','3000','2'],input=s.inp+f"{s.ix[y]} 0 \n",capture_output=True,text=True).stdout.split(); return r[0] if r else '?'
def solve(D,U,secs,say=lambda *a:None):
    """돌려줌: (답 W/L/?, '확실' 또는 '어림')"""
    y=U[-1][-1]; f=tempfile.NamedTemporaryFile('w',suffix='.txt',delete=False); f.write(D.board(U)); f.close()
    try:
        r=ask(build('bx'),f.name,[D.task(y)],min(secs,15),LG='20')[D.task(y)]
        if r!='?': return r,'확실'
        tk={v:D.task(v) for v in D.SY}; q=ask(build('big'),f.name,list(tk.values()),0.05,20); V={v:q.get(tk[v],'?') for v in D.SY}; say('글자마다 짧게 풀기: 받은 쪽 승',sum(x=='W' for x in V.values()),'패',sum(x=='L' for x in V.values()),'모름',sum(x=='?' for x in V.values()))
    finally: os.unlink(f.name)
    if V[y]!='?': return V[y],'확실'
    o=collections.defaultdict(set); [o[a].add(b) for (a,b) in D.TY if any(w not in U for w in D.G[a,b])]; say('낼 수 있는 끝 글자: 상대가 지는 글자',sorted({b for h in D.H[y] for b in o[h] if V[b]=='L'}),'모르는 글자',sorted({b for h in D.H[y] for b in o[h] if V[b]=='?'}))
    R={y}; fr=[y]
    while fr:
        for h in D.H[fr.pop()]:
            for b in o[h]:
                if V[b]=='?' and b not in R: R.add(b); fr.append(b)
    hs={h for s in R for h in D.H[s]}; W=[w for (a,b) in D.TY if a in hs and b in R for w in D.G[a,b] if w not in U]; e=Eng(W,{s:D.H[s] for s in R},secs); say('어려운 덩어리: 글자',len(R),'단어',len(W))
    if e.n>512: say('덩어리가 512글자를 넘어 여기서 멈춤'); return '?','어림'
    r=e.ask(y); return (r if r in 'WL' else '?'),'어림'
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--dict',nargs='+',required=True); a.add_argument('--secs',type=float,default=60); a.add_argument('--moves',nargs='+',required=True); a=a.parse_args(); t0=time.time(); say=lambda *z:print(f'[{time.time()-t0:.0f}초]',*z,flush=True); D=Dict(read(a.dict)); U=a.moves
    say('사전: 받은 글자',len(D.T),'단어',len(D.al))
    if D.odd: say('주의: 첫 글자만으로 낼 수 있는 단어가 정해지지 않는 글자가 있어 이 도구가 맞지 않음',D.odd[:10]); sys.exit(1)
    for i,w in enumerate(U):
        if w not in D.al: say('목록에 없는 단어:',w); sys.exit(1)
        if w in U[:i]: say('이미 쓴 단어:',w); sys.exit(1)
        if i and w not in D.T.get(U[i-1][-1],[]): say('이을 수 없음:',U[i-1],'→',w); sys.exit(1)
    y=U[-1][-1]; n=[w for w in D.T.get(y,[]) if w not in U]; say('받은 글자',y,'/ 낼 수 있는 단어',len(n),n[:12]); r,k=solve(D,U,a.secs,say); say(f'답({k}):',{'W':f'{U[-1]} 를 낸 쪽이 진다','L':f'{U[-1]} 를 낸 쪽이 이긴다','?':'아직 모름'}[r])
