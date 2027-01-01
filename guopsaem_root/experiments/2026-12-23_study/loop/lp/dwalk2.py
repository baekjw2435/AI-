"""dwalk2.py (뻑에서의 훔치기: P 뻑뻑 남음, Q 뻑뻑 씀, 둘 다 뻑하면까지 씀, 면 을 상대가 받음. 시작은 D' 꼴) 이름 바탕 길목 초 한도 : 훔치기 짝 걷기의 크기 어림(크누스). P: 뉘뉘 남은 판, Q: 뉘뉘 쓴 판(둘 다 뉘우춤·춤가락 씀).
D(y)= P(y)=W 또는 Q(y)=L. D'(y)= P(y)=L 또는 Q(y)=W. D(락)이면 뉘 는 W. D(y) 는 모든 답 m 에서 D'(ym) 이면 참, D'(y) 는 모든 답 m 에서 D(ym) 이면 참"""
import sys,os,pickle,collections,time,random; a_=sys.argv; X0=int(a_[3]); SEC=float(a_[4]); LIM_=float(a_[5]); sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_)
G=e.gi; t0=time.time(); M={}; nq=[0]
def ask(y,b,sec=None):
    k=(y,tuple(sorted(b)))
    if k in M: return M[k]
    nq[0]+=1; w.write(f"-60 {y} {len(b)} {' '.join(map(str,b))} 0 {sec or LIM_} 20000\n"); w.flush(); q=r.readline().split()[0]; M[k]=q if q in 'LW' else '?'; return M[k]
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g]]
nn=G['뻑뻑']; RE={g for g in range(N) if Sy[to[g]]=='뻑'}
def st(t,y,b):
    """참 1 / 거짓 0 / 모름 None"""
    p=ask(y,b); 
    if p==('W' if t else 'L'): return 1
    q=ask(y,b+[nn])
    if q==('L' if t else 'W'): return 1
    return 0 if p!='?' and q!='?' else None
R_=random.Random(1); p=[int(t) for t in path(X0)]; b0=pre+p+[G[t] for t in '뉘우춤,춤가락,낙타사슴,슴뻑,뻑하면'.split(',')]; print({t:b0.count(G[t])-cap[G[t]] for t in ['낙타사슴','슴뻑','뻑하면','뻑뻑']}); est=[]; bad=collections.Counter(); dep=[]; fr=collections.Counter()
print('시작',len(p),st(0,ix['면'],b0),flush=True)
while time.time()-t0<SEC:
    y,b,t,pr,tot,L_=ix['면'],list(b0),0,1.,1.,[]
    while True:
        K=kids(y,b); c=[(g,st(1-t,to[g],b+[g])) for g in K]; f=[g for g,v in c if v==0]; u=[g for g,v in c if v is None]
        if f:
            # 거짓인 답이 있다: t 면 P 에서 다른 이기는 답이 있어야 하고, 아니면 Q 에서
            bad[('D' if t else "D'")+Sy[y]+':'+'/'.join(nm(g) for g in f[:3])]+=1
        if not u: break
        pr*=len(u); tot+=pr; g=R_.choice(u); L_.append(nm(g)+f'({len(u)})'); b=b+[g]; y=to[g]; t=1-t
        if time.time()-t0>SEC or len(L_)>60: break
    est.append(tot); dep.append(len(L_)); 
    if len(est)<=6: print(f'{tot:.3g}',' '.join(L_)[:330],flush=True)
print('번',len(est),f'어림 평균 {np.mean(est):.3g} 가운데값 {np.median(est):.3g}','깊이',np.mean(dep),max(dep),'물음',nq[0],'거짓',bad.most_common(20)); w.close()
