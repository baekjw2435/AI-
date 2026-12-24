"""줄인 판 풀이기: 바탕(이미 쓴 단어)에서 닫힘으로 정해진 글자를 빼고 남은 글자·단어만 풀이기에 넣는다.
정해진 글자의 표시는 뒤에서도 유지된다(README 25-11 보조 사실). 저장할 때는 바탕 단어 '쓰임' 조건과 근거 단어 '남음' 조건을 되붙여, 원래 규칙만 아는 vchk가 온전한 판에서 검사하게 한다."""
import sys,os,subprocess,collections; sys.path[:0]=['.','lp','cross']; from naive import W as WW,acc
HOLE=os.environ.get('HOLE','')
def static(base):
    u=set(base); al=[w for w in WW if w not in u]; ex=collections.defaultdict(list); HOLE and ex[HOLE]; [ex[x].append(w) for w in al for x in acc[w]]; S=set(ex)|{w[-1] for w in al}|{w[-1] for w in WW}; val={}; sup={}; ch=True
    while ch:
        ch=False
        for s in sorted(S):
            if s in val or s==HOLE: continue # 모르는 자리는 이름표를 붙이지 않는다
            g=[w for w in ex[s] if val.get(w[-1])=='L']
            if g: val[s]='W'; sup[s]=g[0]; ch=True
            elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'; ch=True
    return val,sup,ex,al
class Eng:
    def __init__(s,base,exe,secs=5,tt=12,opts='',env=None):
        s.base=list(base); s.val,s.sup,ex,al=static(base); und=sorted(x for x in ex if x not in s.val); s.S=und; s.ix={x:i for i,x in enumerate(und)}; g=collections.OrderedDict()
        for w in al:
            if w[-1] in s.ix and any(x in s.ix for x in acc[w]): g.setdefault((tuple(acc[w]),w[-1]),[]).append(w)
        s.g=list(g.values()); s.gi={w:i for i,ws in enumerate(s.g) for w in ws}; L=[]
        for (sr,t),ws in g.items(): r=[s.ix[x] for x in sr if x in s.ix]; L.append(f"{len(r)} {' '.join(map(str,r))} {s.ix[t]} {len(ws)} {len(ws)}")
        s.p=subprocess.Popen([exe,str(secs),str(tt),'3000',os.environ.get('LEM','2')],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=dict(os.environ,**(env or {}))); s.p.stdin.write(f"{len(und)} {len(L)}\n"+'\n'.join(L)+'\n'); [s.p.stdin.write('-20 '+o+'\n') for o in (opts+';'+os.environ.get('XOPT','')+(f';HOLE {s.ix[HOLE]}' if HOLE else '')).split(';') if o.strip()]
        if HOLE and os.environ.get('BLOCK'): # 봉인 규칙: 들어오는 단어를 풀이기가 모두 알고(또는 정말 막혔고) 고리는 그 글자에서만 낼 수 있는 글자
            bl=set(os.environ['BLOCK'].split(',')); inw=collections.defaultdict(list); [inw[w[-1]].append(w) for w in WW]; s.seal=[]
            for z in und:
                lp_=[w for w in inw[z] if acc[w]==[z] or list(acc[w])==[z]]; ot=[w for w in inw[z] if w not in lp_]
                if z!=HOLE and lp_ and all(w in s.gi for w in lp_) and all(w in s.gi or w in bl for w in ot): s.seal.append(z); s.p.stdin.write(f'-20 SEALZ {s.ix[z]}\n')
        s.b=set(base); s.nb=s.nodes=0; s.sec=0
    def sett(s,t): s.p.stdin.write(f'-2 {t}\n')
    def ask2(s,used,y):
        if y in s.val: s.last=''; s.nodes=0; s.sec=0; return s.val[y]
        u=[s.gi[w] for w in used if w not in s.b and w in s.gi]; bad=[w for w in used if w not in s.b and w not in s.gi]
        # 정해진 글자에 얽힌 단어를 쓴 것으로 쳐도 표시가 유지되는 것만 허용: 근거 단어면 안 된다
        assert not any(w in s.sup.values() for w in bad),bad
        s.p.stdin.write(f"{s.ix[y]} {len(u)} {' '.join(map(str,u))}\n"); s.p.stdin.flush(); s.last=l=s.p.stdout.readline(); t=l.split(); s.nodes=int(t[t.index('nodes')+1]); s.nb=int(t[t.index('boxes')+1]); s.sec=float(t[t.index('p')-1][:-1]); return l[0]
    def id(s): return int(s.last.split(' id ')[1].split()[0]) if s.last else None
    def frame(s):
        """vchk용 묶음/글자/상수 조건"""
        SY=open('lp/nx_b.syl').read().split(); si={x:i for i,x in enumerate(SY)}; rest=collections.OrderedDict(); G2=[list(ws) for ws in s.g]
        for w in WW:
            if w not in s.gi and acc[w]: rest.setdefault((tuple(acc[w]),w[-1],w in s.b),[]).append(w)
        add=[]; supg={(tuple(acc[w]),w[-1]) for w in s.sup.values()}
        for (sr,t,ub),ws in rest.items():
            i=len(G2); G2.append(ws)
            if ub: add.append(f'{i},0,0')
            elif (sr,t) in supg: add.append(f'{i},1,-1')
        return SY,si,G2,add
