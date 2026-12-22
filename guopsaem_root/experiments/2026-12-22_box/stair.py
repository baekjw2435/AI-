"""계단: 풀이기 하나에 첫 단어 1개짜리, 2개짜리, 3개짜리… 판을 차례로 묻는다(규칙은 계속 쌓인다).
python3 stair.py 크기 문제당초 총초 xa 글자들|all  [제외쌍 없음]"""
import sys, time, itertools; from live import *
FW=[w for w in F if w[0]=='면']; SH={v:k for k,v in NM.items()}; sh=lambda w: SH.get(w,w[1:])
def start(secs,xa,tt=16,exe='./box14'): return Live(F,secs=secs,xa=xa,tt=tt,exe=exe)
def askset(L,X): L.mem.setdefault('n',0); return L.ask2([w for w in FW if w not in X],'면')
def ask2(s,used,syl):
    s.p.stdin.write(f"{s.b.ix[syl]} {len(used)} {' '.join(str(s.b.gi[w]) for w in used)}\n"); s.p.stdin.flush(); l=s.p.stdout.readline(); s.last=l; t=l.split(); s.nodes=int(t[t.index('nodes')+1]); s.nb=int(t[t.index('boxes')+1]); s.sec=float(t[t.index('p')-1][:-1]); return l[0]
Live.ask2=ask2
def sett(s,t): s.p.stdin.write(f'-2 {t}\n')
Live.sett=sett
def dumpall(s,path,ids): s.p.stdin.write(f"-3 {path} {len(ids)} {' '.join(map(str,ids))}\n"); s.p.stdin.flush(); assert s.p.stdout.readline().strip()=='D'
Live.dumpall=dumpall
Live.id=lambda s: int(s.last.split(' id ')[1].split()[0])
if __name__=='__main__':
    K=int(sys.argv[1]); secs=float(sys.argv[2]); tot=float(sys.argv[3]); xa=sys.argv[4]; A=[w for w in FW if w not in ('면흉','면벨벳','면플란넬','면후란넬','면절정쟁')] if sys.argv[5]=='all' else [nm(c) for c in sys.argv[5].split(',')]
    L=start(secs,xa); t0=time.time(); res={}
    for k in range(1,K+1):
        skip=0; c={'W':0,'L':0,'?':0}; open_=[]; hard=[]; ts=time.time()
        for X in itertools.combinations(A,k):
            if time.time()-t0>tot: break
            if any(res.get(Y)!='L' for Y in itertools.combinations(X,k-1)) and k>1: skip+=1; continue
            r=askset(L,X); c[r]+=1; res[X]=r
            if r!='L': open_.append(','.join(map(sh,X))+r)
            if L.nodes>3000: hard.append((L.nodes,','.join(map(sh,X))))
        print(f'{k}개:',c,'건너뜀',skip,'%.0f초'%(time.time()-ts),'규칙',L.nb,'| 못 풂/이김:',' '.join(open_)[:600],'| 오래 걸린 것:',sorted(hard)[-8:],flush=True)
