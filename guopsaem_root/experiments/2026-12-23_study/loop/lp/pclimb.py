"""climb.py 이름 바탕 개수 초 : 못 푼 면L 자리마다 고리 짝을 모두 쓴 판을 먼저 풀고, 짝을 하나씩 되돌려 넣으며 방금 푼 증명을 따라 걷는다. 어디까지 올라가는지 본다"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; src_=open('lp/amp3.py').read(); exec(src_[:src_.index("if __name__=='__main__':")])
LM=float(LM); D=f'/tmp/claude-0/s/277957607726/scratchpad/indep/me/lp/dbg_{os.getpid()}'; os.mkfifo(D+'i'); os.mkfifo(D+'o'); open(f'lp/{A}.dbg.t','w').write(f'{D}i {D}o\n'); os.replace(f'lp/{A}.dbg.t',f'lp/{A}.dbg'); w=open(D+'i','w'); r=open(D+'o'); os.unlink(D+'i'); os.unlink(D+'o'); r.readline(); rng=np.random.default_rng(int(os.environ.get('SEED','1'))); T0=time.time(); TL=float(os.environ.get('TL','75'))
def ask(y,v,sec,near):
    for q in (NRO if near else NRZ).split(';'): w.write('-20 '+q+'\n')
    t=time.time(); w.write(f"-60 {y} {len(v)} {' '.join(map(str,v))} 0 {sec} 20000\n"); w.flush(); q=r.readline().split(); return (q[0] if q else '!'),time.time()-t
NRO='PNS 0;NEAR 1'; NRZ='NEAR 0;PNS 1;DN 100000000;NDN 100000000;MOB 2;EPS 1.6'
Z=[x for x in range(n0) if Y[x]==ix['면'] and R[x]==0 and L[x] and V[x]<0]; Z=rng.permutation(Z).tolist() if NM.isdigit() and int(NM)<5000 else [int(t) for t in NM.split(',')]; m=0; tot=collections.Counter()
for x in Z:
    if m>=(int(NM) if NM.isdigit() else 99) or time.time()-T0>TL: break
    u=pre+[int(t) for t in path(x)]; c=canon(u,ix['면'],3)
    if c is None: continue
    m+=1; P=c[2]; s=[]; y=Y[x]; a,t=ask(y,u+[g for p in P for g in p],LM,0); s.append(f'바닥 {a}{t:.1f}'); k=len(P); left=list(P); tt=t
    if a=='L':
        while left and time.time()-T0<TL+20:      # 남은 짝을 하나 빼 본다(되살리기). 안 되면 다른 짝을 해 본다
            ok=False
            for p in list(left):
                q=[z for z in left if z is not p]; v=u+[g for z in q for g in z]; a,t=ask(y,v,LM/2,1); tt+=t
                if a!='L' and a!='W': a,t2=ask(y,v,LM/2,0); tt+=t2; t+=t2
                s.append(f"{nm(p[0])}:{a}{t:.1f}")
                if a=='L': left=q; ok=True; break
                if a=='W': break
            if not ok: break
    tot[(k,k-len(left))]+=1; print(x,'깊이',len(u)-len(pre),'짝',k,'남은 짝',len(left),'풀림' if not left and a=='L' else '',f'{tt:.0f}초 |',' '.join(s),flush=True)
print('짝 수, 되살린 수:',dict(tot)); w.close()
