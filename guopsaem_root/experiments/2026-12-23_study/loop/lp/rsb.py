"""rsb.py 이름앞 초 일꾼 씨앗수 K "쓴단어" "후보길.." "옵션" : 무작위 K묶음을 막은 판에서 시작해 하나씩 되살리며, 후보 뒤 상대 자리의 값이 어떻게 바뀌는지 본다 (L=그 후보가 이김)"""
import sys,os,subprocess,time,signal,random,collections; sys.path.insert(0,'lp'); import eng
pre,mx,N,SD,K,Q,CA,opt=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6],sys.argv[7].split(','),sys.argv[8]
from naive import W as WW,acc
WL=list(WW); todo=[(i,c,s) for s in range(SD) for i,c in enumerate(CA)]; run={}; R=collections.defaultdict(list)
while todo or run:
    while todo and len(run)<N:
        i,pw,s=todo.pop(0); QQ=Q; w=pw
        while '>' in w: a,_,w=w.partition('>'); QQ+=','+a
        us=set((QQ+','+w).split(',')); rnd=random.Random(1000+s); o=WL[:]; rnd.shuffle(o); o=[x for x in o if x not in us and w[-1] not in acc[x]][:K]
        n=f'{pre}{i}_{s}'; env=dict(os.environ,ONE='1',DUMP='',LAST=','.join(o),FIRST='',UNB=''); p=subprocess.Popen([sys.executable,'lp/ld.py',n,w[-1],QQ+','+w,'','',str(int(mx)),'20000',opt],env=env,stdout=open(f'lp/{n}.o','w'),stderr=subprocess.STDOUT,start_new_session=True); run[n]=(p,time.time(),pw,s)
    time.sleep(0.2)
    for n,(p,t,w,s) in list(run.items()):
        if p.poll() is not None or time.time()-t>mx+4:
            try: os.killpg(p.pid,signal.SIGKILL)
            except Exception: pass
            p.wait(); del run[n]; L=[l.split() for l in open(f'lp/{n}.err') if l.startswith('## 묶음')]; L=[t for t in L if t[3]!='?']; v=[t[3] for t in L]; R[w].append((s,sum(1 for _ in open(f'lp/{n}.st'))-len({t[2] for t in L[1:]}) if L else -1,v[-1] if v else '-',''.join(v).count('LW')+''.join(v).count('WL')))
            for e_ in ('o','err','st','all','pid','ck','ck.rest'):
                try: os.remove(f'lp/{n}.{e_}')
                except OSError: pass
for w in CA: r=sorted(R[w]); print(w,'L',sum(x[2]=='L' for x in r),'W',sum(x[2]=='W' for x in r),' '.join(f'{x[2]}{x[1]}/{x[3]}' for x in r),flush=True)
