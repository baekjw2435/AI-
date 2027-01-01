"""myl.py 이름 바탕 개수 : 뉘 길목마다 뉘우춤·춤가락을 쓴 뒤 멸·앙·격 자리의 답. P: 뉘뉘 남음, Q: 뉘뉘 씀"""
import sys,os,pickle,collections,time; a_=sys.argv; PER=int(a_[3]); sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_)
G=e.gi; t0=time.time(); ask=lambda y,b,sec: (w.write(f"-60 {y} {len(b)} {' '.join(map(str,b))} 0 {sec} 20000\n"),w.flush(),r.readline().split())[2]
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g]]
print('앙으로 가는 말',[nm(g) for g in range(N) if Sy[to[g]]=='앙'],'앙에서',[nm(g)+'→'+Sy[to[g]] for g in range(N) if ix['앙'] in src[g]]); print('멸로',[nm(g) for g in range(N) if Sy[to[g]]=='멸'],'멸에서',[nm(g)+'→'+Sy[to[g]] for g in range(N) if ix['멸'] in src[g]],'뉘로',[nm(g) for g in range(N) if Sy[to[g]]=='뉘'])
print('늘 막힌 말 수',len(pre),[nm(g) for g in pre][:60])
C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; C=[x for x in C if Sy[int(Y[x])]=='뉘']; C.sort(key=lambda x:len(path(x))); C=C[::max(1,len(C)//PER)]
for x in C:
    p=[int(t) for t in path(x)]; b=pre+p+[G['뉘우춤'],G['춤가락']]; o_=[]
    for t,bb in (('P',b),('Q',b+[G['뉘뉘']])):
        for c,m in (('멸','격멸'),('앙','격앙')):
            b2=bb+[G[m]]; o_.append(f"{t} {c}:{ask(ix[c],b2,1)[0]} "+' '.join(f'{nm(g)}:{ask(to[g],b2+[g],.5)[0]}' for g in kids(ix[c],b2)))
        o_.append(f"{t} 격:{ask(ix['격'],bb,1)[0]}")
    print(x,len(p),' | '.join(o_),f'{time.time()-t0:.0f}초',flush=True)
    if time.time()-t0>70: break
w.close()
