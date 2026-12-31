"""lad60.py 이름 바탕 길목들 초 : 짝을 되살려 상자를 쌓은 뒤, 막힌 곁가지를 하나씩(짧은 시간부터) 풀어 길목을 끝낸다. 길 B(뉘뉘→뉘우춤→춤가락→상대 락)와 길 A(뉘우춤→춤가락→우리 락) 가운데 상대 락 쪽을 먼저. 곁가지도 필요하면 한 번 더 사다리를 탄다"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); PT=float(os.environ.get('PT','150'))
ny=ix['뉘']; mn=ix['면']; G=e.gi; AK=[0,0.0]
def ak(y,b,l):
    q,t=ask(y,b,l,1); AK[0]+=1; AK[1]+=t; return q
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g] and to[g]>=0]
def ladder(y,b,want,P,dl,ls=(.3,1.,3.)):
    left=list(P)
    if ak(y,b+[g for p in left for g in p],1)!=want: return None
    while left and time.time()<dl:
        ok=None
        for l in ls:
            for p in list(left):
                if time.time()>dl: break
                if ak(y,b+[g for z in left if z is not p for g in z],l)==want: ok=p; break
            if ok: break
        if not ok: break
        left=[z for z in left if z is not ok]
    return left
for x in [int(t) for t in NM.split(',')]:
    u=pre+[int(t) for t in path(x)]; T0=time.time(); dl=T0+PT; AK[:]=[0,0.0]; P=list(canon(u,mn,3)[2]); L0=ladder(ny,u,'W',P,dl); print(x,'사다리 남은 짝',[nm(p[0]) for p in L0] if L0 is not None else '바닥부터 모름',f'{time.time()-T0:.0f}초',flush=True)
    bB=u+[G['뉘뉘'],G['뉘우춤'],G['춤가락']]; bA=u+[G['뉘우춤'],G['춤가락']]; lk=ix['락']; un=None; done=False
    for l in (.5,2,5,10,20):
        K=kids(lk,bB) if un is None else un; un=[]
        for g in K:
            if time.time()>dl: un.append(g); continue
            q=ak(to[g],bB+[g],l)
            if q!='W' and q!='L' and l>=2:
                pp=canon(bB+[g],mn,2)
                if pp: lf=ladder(to[g],bB+[g],'W',pp[2],min(dl,time.time()+l*2),(.2,l*.3)); q=ak(to[g],bB+[g],l) if lf is not None and len(lf)<=1 else q
            if q=='L': print('   상대가 이기는 답',nm(g)); un=None; break
            if q!='W': un.append(g)
        print('   길 B',l,'초까지 못 막은 수',[nm(g) for g in un] if un is not None else 'B는 짐',f'{time.time()-T0:.0f}초 물음 {AK[0]}',flush=True)
        if un is None or not un or time.time()>dl: break
    q=ak(ny,u,3); print('  길목',{'W':'풀림!','L':'짐'}.get(q,'모름'),f'{time.time()-T0:.0f}초 물음 {AK[0]} 셈 {AK[1]:.0f}초',flush=True)
w.close()
