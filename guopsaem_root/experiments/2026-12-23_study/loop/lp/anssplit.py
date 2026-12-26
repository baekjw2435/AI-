"""split.py 자리작업 초 자리.. : 어려운 자리(모든 답을 막아야 하는 쪽)를 상대의 답마다 나눠, 아직 안 풀린 답만 찾는다"""
import sys,os,json; A,T=sys.argv[1],float(sys.argv[2]); XS=[int(x) for x in sys.argv[3:]]; s=open('lp/fv.py').read()
s=s.replace("sv=f'{A}w{I}'","sv=f'{A}sp'"); a=s.index("import eng\nI,NN="); b=s.index("od,fr=live(); cov=set(OK)")
J=json.load(open(f'lp/{A}.lj')); pt=set(J['part'].values()); good=[g for g in J['good'] if g not in pt and os.path.exists(f'lp/{g}.ck')][-14:]
sys.argv=['fv.py','w',A,'0/1','9999',','.join([open(f'lp/{A}.cur').read().strip()]+good)]; exec(s[:s.index("if mode=='m':")]+s[a:b]); od,fr=live()
if not XS: XS=[x for x in od if all(z in OK for g,z in B[x][2])]
def askp(y,path,sec):
    pp=pre+path; e.p.stdin.write(f"-60 {y} {len(pp)} {' '.join(map(str,pp))} 0 {sec} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split(); return a[0] if a[0] in 'WL' else None
left0=[len(g) for g in e.g]
for g in pre: left0[g]=max(0,left0[g]-1)
todo=[]; print('읽음',f'{time.time()-t0:.0f}초',XS,flush=True)
for x in XS:
    p=list(base.path(par,x)); left=left0[:]
    for g in p: left[g]-=1
    y=e.S[B[x][0]]; mv=[g for g in range(len(e.g)) if left[g]>0 and y in eng.acc.get(e.g[g][0],[e.g[g][0][0]])] if isinstance(eng.acc,dict) else [g for g in range(len(e.g)) if left[g]>0 and y in eng.acc[e.g[g][0]]]
    r=[]
    for g in mv:
        z=e.g[g][0][-1]; v=askp(e.S.index(z),p+[g],0.003); r.append((g,z,v))
    todo.append((x,p,y,r)); print('빠르게',x,' '.join(e.g[g][0] for g in p)[-50:],'안 풀린 답',[e.g[g][0] for g,z,v in r if v is None],'우리가 지는 답',[e.g[g][0] for g,z,v in r if v=='L'],len(r),sum(v is not None for _,_,v in r),f'{time.time()-t0:.0f}초',flush=True)
for x,p,y,r in todo:
    out=[]
    for g,z,v in r:
        if v is None: v=askp(e.S.index(z),p+[g],T); v is None and out.append((g,z))
        if v=='L': print('  !! 상대 답',e.g[g][0],'뒤에 우리가 짐')
    print(x,('우리' if B[x][1] else '상대')+'@'+y,'|',' '.join(e.g[g][0] for g in p)[-60:],'| 답',len(r),'바로 앎',sum(v is not None for _,_,v in r),'안 풀린 답:',' '.join(e.g[g][0] for g,z in out),f'{time.time()-t0:.0f}초',flush=True)
e.p.kill()
