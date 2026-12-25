"""rootc.py 이름 : 뿌리 상자의 조건(쓴 것, 남은 것)과 첫 수"""
import sys,pickle
n=sys.argv[1]; S,g,inv=pickle.load(open(f'lp/{n}.meta','rb')); rid=None
for l in open(f'lp/{n}.o'):
    if ' id ' in l: rid=l.split(' id ')[1].split()[0]
rem={w for l in open(f'lp/{n}.o') if l.startswith('남은 묶음') for w in l.split()[2:]}
for l in open(f'lp/{n}.box'):
    if l.startswith(rid+' '):
        a,_,b=l.partition(' |'); t=a.split(); u=[];lo=[]
        for c in t[4:]:
            q,x,z=map(int,c.split(','))
            if z!=-1: u.append(('/'.join(g[q][:2]),z))
            if x>0: lo.append('/'.join(g[q][:2]))
        print(S[int(t[1])],'W' if t[2]=='1' else 'L','쓴 조건',len(u),'남은 조건',len(lo)); print('쓴:',' '.join(f"{w}" for w,z in u if w not in rem)[:1500]); print('자식:',[('/'.join(g[int(x.split(',')[0])][:2]),x.split(',')[1]) for x in b.split()][:8]); break
