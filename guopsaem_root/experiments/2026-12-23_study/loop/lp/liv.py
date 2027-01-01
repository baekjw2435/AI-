"""liv.py 이름 바탕 개수 : 뉘 길목마다, 뻑하면까지 간 면 자리에서 P(뻑뻑 남음)·Q(뻑뻑 씀) 두 판의 산 말과, 그 가운데 위험한 말(끔·듬·슴·짐 으로 가는 말)"""
import sys,os,collections,time; import numpy as np; sys.path[:0]=['.','lp','cross']; import subprocess; P_=subprocess.Popen; import eng,hl
A,BN,K=sys.argv[1:4]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); S=e.S; N=len(e.g); nm=lambda t:e.g[t][0]; cap=[len(g) for g in e.g]; G=e.gi; ix=e.ix; to=[ix.get(g[0][-1],-1) for g in e.g]; src=[[ix[y] for y in eng.acc[g[0]] if y in ix] for g in e.g]
E_=os.environ; pre=[G[w] for w in E_['PRE'].split(',')]+[g for w in E_['BLK'].split(',') if w for g in [G[w]] for _ in e.g[g]]
eng.subprocess.Popen=lambda *a,**k:P_(*a,**dict(k,stderr=open('lp/liv.err','w'))); z=eng.Eng([],'./lp/coreZ71',secs=100,tt=6,opts=''); w,r=z.p.stdin,z.p.stdout
def live(y,b):
    w.write(f"-81 {y} {len(b)} {' '.join(map(str,b))}\n"); w.flush()
    while True:
        l_=r.readline(); q=l_.split()
        if not l_: raise SystemExit(f'계산기가 꺼짐 {z.p.poll()}')
        if q and q[0]=='A': break
    k=int(q[2]); return int(q[1]),[int(t) for t in q[3:3+k]],[int(t) for t in q[4+k:]]
if __name__=='__main__':
    C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; C=[x for x in C if S[Y[x]]=='뉘']; C.sort(key=lambda x:-len(path(x))); C=C[::max(1,len(C)//int(K))]; X={ix[c] for c in '끔듬슴짐'}; t0=time.time(); k=collections.Counter()
    for x in C:
        b=pre+[int(t) for t in path(x)]+[G[t] for t in '뉘우춤,춤가락,낙타사슴,슴뻑,뻑하면'.split(',')]; o_=[]
        if collections.Counter(b)[G['낙타사슴']]>1: print(x,'낙타사슴 이미 씀'); continue
        for t,bb in (('P',b),('Q',b+[G['뻑뻑']])):
            a,zs,gs=live(ix['면'],bb); d=[nm(g) for g in gs if to[g] in X]; o_.append(f'{t} 판정{a} 산 글자 {len(zs)} 산 말 {len(gs)} 위험 {d} 뻑으로 {[nm(g) for g in gs if S[to[g]]=="뻑"]}'); k[t,tuple(d)]+=1
        if len(C)<=12: print(x,len(path(x)),' | '.join(o_),flush=True)
    print(f'{time.time()-t0:.1f}초'); [print(b,a) for a,b in k.most_common(12)]
