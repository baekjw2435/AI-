"""sub.py 자리작업 초 "앞에 붙일 말/말.." 자리.. : 자리 뒤에 (상대 답, 우리 답)을 붙인 판에서 상대의 다음 답마다 풀렸는지 표로. 결과 lp/자리작업.sub"""
import sys,os,json; A,TS=sys.argv[1],float(sys.argv[2]); PX=[q.split('+') for q in sys.argv[3].split('/')]; XS=[int(x) for x in sys.argv[4:]]; s=open('lp/fv.py').read()
s=s.replace("sv=f'{A}w{I}'","sv=f'{A}sb'"); a=s.index("import eng\nI,NN="); b=s.index("od,fr=live(); cov=set(OK)")
J=json.load(open(f'lp/{A}.lj')); pt=set(J['part'].values()); good=[g for g in J['good'] if g not in pt and os.path.exists(f'lp/{g}.ck')][-14:]
sys.argv=['fv.py','w',A,'0/1','9999',','.join([open(f'lp/{A}.cur').read().strip()]+good)]; exec(s[:s.index("if mode=='m':")]+s[a:b]); od,fr=live()
XS=XS or [x for x in od if all(z in OK for g,z in B[x][2])]; Q=[]
def askp(y,path,sec):
    pp=pre+path; e.p.stdin.write(f"-60 {e.S.index(y)} {len(pp)} {' '.join(map(str,pp))} 0 {sec} 20000\n"); e.p.stdin.flush(); a=e.p.stdout.readline().split(); return a[0] if a[0] in 'WL' else None
for x in XS:
    for px in PX:
        p=list(base.path(par,x))+[e.gi[w] for w in px]; left=[len(g) for g in e.g]
        for g in pre+p: left[g]-=1
        if min(left[e.gi[w]] for w in px)<0: continue
        y=px[-1][-1]
        for g in range(len(e.g)):
            if left[g]>0 and y in eng.acc[e.g[g][0]]: Q.append([x,px,e.g[g][0],p+[g],None])
for sec in (0.003,TS):
    for q in Q:
        if q[4] is None: q[4]=askp(q[2][-1],q[3],sec)
    print(sec,f'{time.time()-t0:.0f}초',flush=True)
R=[]
for x in XS:
    for px in PX:
        r=[q for q in Q if q[0]==x and q[1]==px]
        if r: print(x,'+'.join(px),'답',len(r),'이김',sum(q[4]=='W' for q in r),'짐',[q[2] for q in r if q[4]=='L'],'모름',[q[2] for q in r if q[4] is None],flush=True); R.append((x,px,[q[2] for q in r if q[4] is None],[q[2] for q in r if q[4]=='L']))
json.dump(R,open(f'lp/{A}.sub','w'),ensure_ascii=False); e.p.kill()
