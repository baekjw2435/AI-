"""look.py 자리작업 초 자리:말,말.. [자리:말..] : 우리 차례인 작은 자리에서 우리 답마다 상대의 다음 답이 풀렸는지 표로 보여 준다"""
import sys,os,json; A,SEC=sys.argv[1],float(sys.argv[2]); QS=sys.argv[3:]; s=open('lp/need.py').read(); s=s[:s.index("for x in XS:\n")].replace("sys.argv[2]","'2'").replace("A}nd'","A}lk'"); sys.argv=['need.py',A,'2']; exec(s)
for q in QS:
    x,w=q.split(':'); x=int(x); ext=[e.gi[v] for v in w.split(',') if v]; p=list(base.path(par,x))+ext; y=nw[ext[-1]][-1]; print('##',q,'닮은 자리',sum(ask_(list(base.path(par,z))+ext,y)=='W' for z in near(x)),f'{time.time()-t0:.0f}초',flush=True)
    for g in moves(p,y):
        qq=p+[g]; hs=moves(qq,nw[g][-1]); r=[ask_(qq+[h],nw[h][-1]) for h in hs]; r=[ask_(qq+[h],nw[h][-1],SEC) if v is None and 'L' not in r else v for h,v in zip(hs,r)]
        L=[nw[h] for h,v in zip(hs,r) if v=='L']; U=[nw[h] for h,v in zip(hs,r) if v is None]; print('  ',nw[g],f'답 {len(hs)}',('우리가 짐: '+' '.join(L[:4])) if L else '모름 '+str(len(U))+': '+' '.join(U[:14]),flush=True)
e.p.kill()
