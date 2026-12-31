"""core.py 이름 바탕 길목 초 : 짝을 되살려 상자를 쌓은 뒤, 온전한 판에서 못 푼 길만 따라 내려간다. 우리 차례: 모르는 답 가운데 상대의 못 막은 수가 가장 적은 답. 상대 차례: 못 막은 수를 모두 적고 하나를 따라간다"""
import sys; A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_); LM=float(LM); PT=float(os.environ.get('PT','50')); T0=time.time()
ny=ix['뉘']; mn=ix['면']; x=int(NM); u=pre+[int(t) for t in path(x)]; P=list(canon(u,mn,3)[2]); left=list(P)
print('지나온 말',' '.join(nm(g) for g in u[len(pre):])); a=np.array(cap); np.subtract.at(a,u,1); jj=ix['쟁']; print('쟁으로 들어오는 남은 말',[nm(g)+(f'x{a[g]}' if a[g]>1 else '') for g in range(N) if a[g]>0 and to[g]==jj],'쟁에서 나가는',[nm(g)+(f'x{a[g]}' if a[g]>1 else '') for g in range(N) if a[g]>0 and jj in src[g]]); lk=ix['락']; print('락으로 들어오는',[nm(g)+(f'x{a[g]}' if a[g]>1 else '') for g in range(N) if a[g]>0 and to[g]==lk],'면으로',[nm(g)+(f'x{a[g]}' if a[g]>1 else '') for g in range(N) if a[g]>0 and to[g]==mn])
while left:
    ok=None
    for l in (.4,1.5):
        for p in list(left):
            q=[z for z in left if z is not p]; b,t=ask(ny,u+[g for z in q for g in z],l,1)
            if b=='W': ok=p; break
        if ok: break
    if not ok: break
    left=[z for z in left if z is not ok]
print('남은 짝',[nm(p[0])+'-'+nm(p[1]) for p in left],f'{time.time()-T0:.0f}초',flush=True)
def kids(y,b):
    a=np.array(cap); np.subtract.at(a,b,1); return [g for g in range(N) if a[g]>0 and y in src[g] and to[g]>=0]
def scan(y,b,l): return {g:ask(to[g],b+[g],l,1)[0] for g in kids(y,b)}
y,b,me,dp=ny,list(u),True,0
while time.time()-T0<PT and dp<40:
    R1=scan(y,b,LM); un=[g for g in R1 if R1[g] not in 'LW']; good=[g for g in R1 if R1[g]=='L']      # L: 받는 쪽이 진다 = 낸 쪽이 이긴다
    if good: print('  '*dp,'우리' if me else '상대',Sy[y],'이기는 답이 있음',[nm(g) for g in good][:4]); break
    if not un: print('  '*dp,'우리' if me else '상대',Sy[y],'모두 짐'); break
    if me:
        c=[]
        for g in un:
            if time.time()-T0>PT: break
            q=scan(to[g],b+[g],LM*.5); c.append(('L' in q.values(),sum(v not in 'LW' for v in q.values()),g))
        c.sort(); g=c[0][2]; print('  '*dp,'우리',Sy[y],'모르는 답',[(nm(h),n if not bad else '짐') for bad,n,h in c],'→',nm(g),flush=True)
    else: g=un[0]; print('  '*dp,'상대',Sy[y],'막은 수',len(R1)-len(un),'못 막은 수',[nm(h) for h in un],'→',nm(g),flush=True)
    b=b+[g]; y=to[g]; me=not me; dp+=1
w.close()
