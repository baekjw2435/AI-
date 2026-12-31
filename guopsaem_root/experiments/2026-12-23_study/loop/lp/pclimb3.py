"""climb3.py 이름 바탕 개수 초 방식 : 같은 못 푼 면L 자리들을 (A) 통째로 한 번에, (B) 짝을 되살리며 올라가고 막히면 한 수씩 갈라 물어, 자리마다 같은 시간 안에 푸는 수를 견준다. 갈래마다 따로 가른 프로그램에서 돈다"""
import sys; A,BN,NM,LM,MODE=sys.argv[1:6]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb2.py').read(); s_=s_[:s_.index("def solve(y,b,l,d,dl):")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); PER=float(LM); y0=ix['면']
def q1(y,b,l,near):
    NQ[0]+=1; return ask(y,b,l,near)[0]
def split(y,b,l,d,dl):
    """통째로 묻고, 모르면 한 수씩 갈라 묻는다(깊이 d). 정해지면 그 자리를 다시 물어 상자로 굳힌다"""
    q=q1(y,b,l*.5,1)
    if q not in 'LW': q=q1(y,b,l*.5,0)
    if q in 'LW' or d==0 or time.time()>dl: return q
    K=kids(y,b); ra={}
    for g in K:
        if time.time()>dl: return '?'
        ra[g]=q1(to[g],b+[g],l*.5,1)
        if ra[g]=='L': return 'W' if q1(y,b,1,0)=='W' else 'w'
    un=sorted((g for g in K if ra[g] not in 'LW'),key=lambda g:len(kids(to[g],b+[g])))
    if d>=2 and len(un)>3: return '?'      # 갈라도 너무 많이 막힌 곳은 접는다
    for g in un:
        r_=split(to[g],b+[g],l,d-1,dl)
        if r_ in 'Ll': return 'W' if q1(y,b,1,0)=='W' else 'w'
        if r_ not in 'Ww': return '?'
    q=q1(y,b,1,0); return q if q in 'LW' else 'l'
Z=[x for x in range(n0) if Y[x]==y0 and R[x]==0 and L[x] and V[x]<0 and TR[x]<20]; Z=rng.permutation(Z).tolist()[:int(NM)]; res=collections.Counter(); tt=0
for x in Z:
    u=pre+[int(t) for t in path(x)]; t0=time.time(); dl=t0+PER; NQ[0]=0; note=''
    if MODE=='A': a=q1(y0,u,PER,1)
    elif MODE=='S': 
        a='?'; l=0.5
        while a=='?' and time.time()<dl: a=split(y0,u,l,2,dl); l*=2
    else:
        c=canon(u,y0,3); left=list(c[2]) if c else []; l=0.3; a='?'
        while time.time()<dl:
            b=u+[g for p in left for g in p]; a=split(y0,b,l,1 if l<1 else 2,dl) if left else split(y0,u,l,2,dl)
            if a in 'Ll' and not left: break
            if a in 'Ww': note='뒤집힘?'; break
            ok=a in 'Ll'
            if ok:
                ok=False
                for p in list(left):
                    if time.time()>dl: break
                    q_=[z for z in left if z is not p]; r_=split(y0,u+[g for z in q_ for g in z],l,1 if l<1 else 2,dl)
                    if r_ in 'Ll': left=q_; ok=True; break
            if not ok: l*=2
        note+=f' 남은 짝 {len(left)}'; a=a if not left else '?'
    t=time.time()-t0; tt+=t; res['풀림' if a in 'LlWw' and a!='?' else '모름']+=1; print(x,'깊이',len(u)-len(pre),a,f'{t:.1f}초 물음 {NQ[0]}{note}',flush=True)
print(MODE,dict(res),f'{tt:.0f}초'); w.close()
