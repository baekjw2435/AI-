"""ncn.py 이름 바탕 개수 : 안 풀린 뉘 길목에서 낼 수 있는 답마다(뉘우춤 춤가락 락 까지) 바라는 답의 가장 가까운 상자와 어긋난 조건"""
import sys,os,pickle,collections,time; a_=sys.argv; PER=int(a_[3]); sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_)
import random; C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; C=[x for x in C if Sy[int(Y[x])]=='뉘']; C.sort(key=lambda x:len(path(x))); C=C[::max(1,len(C)//PER)]; t0=time.time(); w.write('-20 HNW 30\n'); w.flush(); G=e.gi
def q80(y,b,want,K=4):
    w.write(f"-80 {K} {want} {y} {len(b)} {' '.join(map(str,b))}\n"); w.flush(); q=r.readline().split(); i=2; o=[]
    for _ in range(int(q[1])):
        v,m=float(q[i]),int(q[i+2]); i+=3; z=[]
        for _ in range(m): g,d,u=map(int,q[i:i+3]); i+=3; z.append(f'{nm(g)}{d:+d}')
        o.append(f'{v:g}:'+','.join(z))
    return ' | '.join(o)
for x in C:
    if time.time()-t0>45: print('시간 끝'); break
    b=pre+[int(t) for t in path(x)]; c=collections.Counter(b); print('==',x,len(path(x)),' '.join(nm(int(t)) for t in path(x))[-90:])
    if c[G['뉘우춤']]<cap[G['뉘우춤']]:
        y=ix['춤']; b2=b+[G['뉘우춤']]
        for g in [G[t] for t in ('춤가락','춤꾼','춤알못')]:
            if c[g]<cap[g]: print('   뉘우춤',nm(g),'우리',Sy[to[g]],'W |',q80(to[g],b2+[g],1))
    for t in ('뉘뉘','뉘엿'): 
        if c[G[t]]<cap[G[t]]: print('  ',t,'상대',Sy[to[G[t]]],'L |',q80(to[G[t]],b+[G[t]],0,3),flush=True)
w.close()
