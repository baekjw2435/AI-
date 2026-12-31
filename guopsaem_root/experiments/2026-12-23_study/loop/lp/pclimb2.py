"""climb2.py 이름 바탕 개수 초 : climb.py 에 '막히면 한 수(두 수) 갈라 묻기'를 넣은 것. 끝까지 올라가 원래 판이 풀리는 비율과 시간을 잰다. 환경 G1=글자 RR=승패(0) TL=전체 시간"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); NQ=[0]
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g] and to[g]>=0]
def q2(y,b,l):
    NQ[0]+=1; q,t=ask(y,b,l*.5,1)
    if q not in 'LW': q,t=ask(y,b,l*.5,0)
    return q
def solve(y,b,l,d,dl):
    """받은 글자 y, 쓴 단어 b. d 단계까지 갈라 묻는다. 갈라서 정해지면 다시 한 번 물어 상자로 만든다"""
    q=q2(y,b,l)
    if q in 'LW' or d==0 or time.time()>dl: return q
    K=kids(y,b); r={g:q2(to[g],b+[g],l) for g in K}; bad=0
    if 'L' in r.values(): return 'W' if ask(y,b,2,0)[0]=='W' else '?'
    for g in sorted((g for g in K if r[g] not in 'LW'),key=lambda g:len(kids(to[g],b+[g]))):
        if time.time()>dl: return '?'
        r[g]=solve(to[g],b+[g],l,d-1,dl)
        if r[g]=='L': return 'W' if ask(y,b,2,0)[0]=='W' else '?'
        if r[g] not in 'LW': return '?'      # 하나라도 모르면 이 자리는 지금 못 정한다
    q=ask(y,b,2,1)[0]; return q if q in 'LW' else ('L*' if all(v=='W' for v in r.values()) else '?')
y0=ix[os.environ.get('G1','면')]; Z=[x for x in range(n0) if Y[x]==y0 and R[x]==0 and L[x] and V[x]<0]; Z=rng.permutation(Z).tolist() if NM.isdigit() and int(NM)<5000 else [int(t) for t in NM.split(',')]; m=0; res=collections.Counter(); T0=time.time()
for x in Z:
    if m>=(int(NM) if NM.isdigit() and int(NM)<5000 else 99) or time.time()-T0>TL: break
    u=pre+[int(t) for t in path(x)]; c=canon(u,y0,3)
    if c is None: continue
    m+=1; P=c[2]; t0=time.time(); NQ[0]=0; dl=t0+float(os.environ.get('PER','25')); s=[]; left=sorted(P,key=lambda p:nm(p[0]) not in ('휼방지쟁','탁자형')); a=solve(y0,u+[g for p in P for g in p],LM,2,dl); s.append('바닥'+a)
    while a[0]=='L' and left and time.time()<dl:
        ok=False
        for d in (0,1,2):
            for p in list(left):
                if time.time()>dl: break
                q=[z for z in left if z is not p]; b=solve(y0,u+[g for z in q for g in z],LM,d,dl)
                if b[0]=='L': left=q; ok=True; s.append(nm(p[0])+('' if d==0 else f'({d})')+b[1:]); break
                if b=='W': s.append(nm(p[0])+':W'); ok=None; break
            if ok or ok is None: break
        if not ok: break
    f='풀림' if a[0]=='L' and not left else '뒤집힘' if s[-1].endswith(':W') else '남음'; res[f]+=1; print(x,'깊이',len(u)-len(pre),'짝',len(P),'남은 짝',' '.join(nm(p[0]) for p in left),f,f'{time.time()-t0:.0f}초 물음 {NQ[0]} |',' '.join(s)[-160:],flush=True)
print(dict(res)); w.close()
