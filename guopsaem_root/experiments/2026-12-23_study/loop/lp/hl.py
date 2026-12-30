"""hl.py 이름 바탕 : hub 저장본(펼친 자리 포함)에서 지금 막고 있는 자리(아래가 다 풀렸는데 못 푼 것)를 글자별로, 그리고 가장 짧은 길로 보인다"""
import sys,os,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import eng,nbase
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
def load(A,BN):
    eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); E=os.environ; BLK=[w for w in E['BLK'].split(',') if w]; o=nbase.load(f'lp/{BN}.ck'); pre=[e.gi[w] for w in E['PRE'].split(',')]+[g for w in BLK for g in [e.gi[w]] for _ in e.g[g]]; av=[len(g) for g in e.g]
    for g in pre: av[g]-=1
    nbase.legal(o,av); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); n0=o.n; m=len(d['xy']); n=n0+m; Y=np.concatenate([o.y,d['xy']]); R=np.concatenate([o.r,d['xr']]); PAR=np.concatenate([o.par,d['xpar']]); PG=np.concatenate([o.pg,d['xpg']]); KS=np.concatenate([o.ptr[:-1],d['xks']]); KL=np.concatenate([np.diff(o.ptr),d['xkl']]); KN=np.concatenate([o.kn,d['kn2']]); KS[d['ox']]=d['oks']; KL[d['ox']]=d['okl']; TR=np.concatenate([d['tr'][:n0],d['xtr']]); V=np.full(n,-1,np.int8); fr_=np.nonzero(nbase.free(f'lp/{BN}.ck',n0,[e.gi[w] for w in E['REV'].split(',')],[len(g) for g in e.g])==1)[0]; V[fr_]=R[fr_]; V[d['xs']]=d['vs']
    L=np.zeros(n,np.int8); fr=[o.root]; L[o.root]=1
    while fr:
        q=[]
        for x in fr:
            for z in KN[KS[x]:KS[x]+KL[x]]:
                if not L[z] and V[z]<0: L[z]=1; q.append(int(z))
        fr=q
    def path(x):
        r=[]
        while PAR[x]>=0: r.append(int(PG[x])); x=PAR[x]
        return r[::-1]
    rd=[int(x) for x in np.nonzero(L)[0] if all(V[z]>=0 for z in KN[KS[x]:KS[x]+KL[x]])]
    return e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path
if __name__=='__main__':
    e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=load(*sys.argv[1:3]); h=[x for x in rd if TR[x]>=0.4]; c=collections.defaultdict(list); [c[int(Y[x]),int(R[x])].append(x) for x in h]; print('남은',int(L.sum()),'막는 자리',len(h),'펼친 것',sum(x>=n0 for x in h))
    for k,v in sorted(c.items(),key=lambda q:-len(q[1]))[:int(sys.argv[3]) if len(sys.argv)>3 else 14]:
        v.sort(key=lambda x:len(path(x))); print('■',e.S[k[0]],'우리' if k[1] else '상대',len(v),collections.Counter(round(float(TR[x]),1) for x in v).most_common(4))
        for x in v[:2]: print('    ',len(path(x)),' '.join(e.g[g][0] for g in path(x))[-110:],'| 자식',KL[x])
