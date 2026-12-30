"""hsv.py 이름 바탕 : hub 저장본에서 어려운 자리의 글자·길을 보여 준다"""
import sys,collections; import numpy as np; sys.path[:0]=['.','lp','cross']; import eng,nbase
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts=''); A,B=sys.argv[1:3]; o=nbase.load(f'lp/{B}.ck'); d=np.load(f'lp/{A}.hs.npz',allow_pickle=True); n=o.n; V=np.full(n,-1,np.int8); xs=d['xs']; xs1=xs[xs<n]; V[xs1]=1; tr=d['tr'][:n]
# 남은 것(live)은 뿌리에서 저장된 자리(덮임)를 만나면 멈추며 내려간다. 저장되지 않은 '그대로 쓰는' 자리는 모름으로 보이므로 한도 0 인 것은 뺀다
L=np.zeros(n,np.int8); fr=[o.root]; L[o.root]=1
while fr:
    q=[]
    for x in fr:
        for j in range(o.ptr[x],o.ptr[x+1]):
            z=o.kn[j]
            if not L[z] and V[z]<0: L[z]=1; q.append(z)
    fr=q
h=[x for x in np.nonzero(L)[0] if tr[x]>=0.49]; c=collections.Counter((e.S[o.y[x]],'우리' if o.r[x] else '상대') for x in h); print('어려운 자리',len(h),c.most_common(25))
k0=collections.Counter(len(range(o.ptr[x],o.ptr[x+1])) for x in h); print('자식 수',k0.most_common(6)); seen=collections.Counter()
for x in h:
    k=(e.S[o.y[x]],int(o.r[x])); seen[k]+=1
    if seen[k]<=1 and len(seen)<=22: print(e.S[o.y[x]],'이김' if o.r[x] else '짐','자식',[e.g[g][0] for g in o.kg[o.ptr[x]:o.ptr[x+1]]][:5],'|',' '.join(e.g[g][0] for g in nbase.path(o,x))[-95:])
