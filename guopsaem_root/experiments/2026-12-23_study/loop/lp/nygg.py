"""nygg.py 이름 바탕 초 끝시각 : 못 푼 잎(우리 면)에서 지는 말을 짧게(1초) 걸러 낸 뒤, 남은 말 가운데 (바라던 답에 가까운 비)가 가장 좋은 하나만 길게 묻는다"""
import sys,os,collections,time,subprocess; RP_=subprocess.Popen; a_=sys.argv; sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ","").replace('r.readline(); rng=','KL_=r.readline().split(); rng='); assert 'KL_' in s_; import signal; signal.alarm(420); exec(s_); signal.alarm(0); subprocess.Popen=RP_
A=a_[1]; SEC=float(a_[3]); END=float(a_[4]); gen=int(open(f'/proc/{KL_[1]}/stat').read().rsplit(')',1)[1].split()[1]); base=int(KL_[2]); TR_='lp/nyleaf.try'; open(TR_,'a').close(); out=lambda *q:print(time.strftime('%H:%M:%S',time.gmtime(time.time()+32400)),*q,flush=True)
def say(m): w.write(m+'\n'); w.flush(); return r.readline().split()
dirty=lambda: next(int(l.split()[1])//1024 for l in open(f'/proc/{KL_[1]}/smaps_rollup') if l.startswith('Private_Dirty')); out('시작 갈래',KL_[1],'본',gen,'상자',base); n=ok=0


import json,re
ask=lambda y,want,p,t:say(f"-83 {y} {want} {len(p)} {' '.join(map(str,p))} {t} 20000 100 300 0 1 0 2 0")
LF=[json.loads(l) for l in open(f'lp/{A}.one')]; tr=collections.Counter(open('lp/nyleaf.try').read().split()); cr={l.split()[0] for l in open(f'lp/{A}.crits')}; no=set(open('lp/nyleaf.no').read().split())
Z=[d for d in LF if d[3]==1 and Sy[d[1]]=='면' and tr[str(d[0])]>=1 and str(d[0]) not in no and any(str(q[0]) in cr for q in d[5])]; Z.sort(key=lambda d:len(d[4])); Z=Z[::max(1,len(Z)//10)][:10]; out('잎',len(Z)); c9=Sy.index('첩'); m9=Sy.index('면'); r9=collections.Counter()


for d in Z:
    u=pre+d[4]; cu=collections.Counter(u); mv={}; t=time.time()
    for g in range(N):
        if m9 in src[g] and cu[g]<cap[g]: mv.setdefault(to[g],g)
    op=[]; win=0
    for z,g in mv.items():
        q=ask(z,0,u+[g],1.0)
        if q[1]=='L': win=1; break
        if q[1]=='?': k=q.index('P'); op.append((int(q[k+1])/max(1,int(q[k+2])),g,z,int(q[k+2]),int(q[k+1])))
    if win or not op: r9['짧게 이김' if win else '모두 지는 말']+=1; out(d[0],dict(r9)); continue
    op.sort(reverse=True); _,g,z,a1,b1=op[0]; t1=time.time(); q=ask(z,0,u+[g],SEC); k=q.index('P'); r9[{'L':'풀림','W':'그 말 짐','?':'못 품'}[q[1]]]+=1
    out(d[0],len(d[4]),'뉘',[x[0] for x in d[5]],'남은 말',len(op),nm(g),f'{a1}:{b1}','길게 물은 답',q[1],f'{time.time()-t1:.0f}초 {q[k+2]}:{q[k+1]}',dict(r9))
w.close()
