"""nych.py 이름 바탕 초 끝시각 : 못 푼 잎(우리 면이 이기길 바람)에서 예상한 말(첩으로 가는 말)만 바로 물었을 때와 잎을 통째로 물었을 때를 같은 시간으로 견준다"""
import sys,os,collections,time,subprocess; RP_=subprocess.Popen; a_=sys.argv; sys.argv=['amp3.py',a_[1],a_[2],'1','1']; s_=open('lp/climb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ","").replace('r.readline(); rng=','KL_=r.readline().split(); rng='); assert 'KL_' in s_; import signal; signal.alarm(420); exec(s_); signal.alarm(0); subprocess.Popen=RP_
A=a_[1]; SEC=float(a_[3]); END=float(a_[4]); gen=int(open(f'/proc/{KL_[1]}/stat').read().rsplit(')',1)[1].split()[1]); base=int(KL_[2]); TR_='lp/nyleaf.try'; open(TR_,'a').close(); out=lambda *q:print(time.strftime('%H:%M:%S',time.gmtime(time.time()+32400)),*q,flush=True)
def say(m): w.write(m+'\n'); w.flush(); return r.readline().split()
dirty=lambda: next(int(l.split()[1])//1024 for l in open(f'/proc/{KL_[1]}/smaps_rollup') if l.startswith('Private_Dirty')); out('시작 갈래',KL_[1],'본',gen,'상자',base); n=ok=0


import json,re
ask=lambda y,want,p,t:say(f"-83 {y} {want} {len(p)} {' '.join(map(str,p))} {t} 20000 100 300 0 1 0 2 0")
LF=[json.loads(l) for l in open(f'lp/{A}.one')]; tr=collections.Counter(open('lp/nyleaf.try').read().split()); cr={l.split()[0] for l in open(f'lp/{A}.crits')}; no=set(open('lp/nyleaf.no').read().split())
Z=[d for d in LF if d[3]==1 and Sy[d[1]]=='면' and tr[str(d[0])]>=1 and str(d[0]) not in no and any(str(q[0]) in cr for q in d[5])]; Z.sort(key=lambda d:len(d[4])); Z=Z[::max(1,len(Z)//10)][:10]; out('잎',len(Z)); c9=Sy.index('첩'); m9=Sy.index('면'); r9=collections.Counter()
W=[g for g in range(N) if m9 in src[g] and to[g]==c9]; out('면첩 말',[nm(g) for g in W])
for d in Z:
    u=pre+d[4]; g=next((g for g in W if u.count(g)<cap[g]),None)
    if g is None: out(d[0],'면첩 없음'); continue
    t=time.time(); q=ask(c9,0,u+[g],SEC); i=q.index('P'); t1=time.time()-t; r9['예상한 말']+=q[1]=='L'; r9['예상한 말 반대']+=q[1]=='W'
    t=time.time(); z=ask(m9,1,u,SEC); k=z.index('P'); r9['통째로']+=z[1]=='W'; r9['통째로 반대']+=z[1]=='L'
    out(d[0],len(d[4]),'예상한 말',q[1],f'{t1:.1f}초 가까움 {q[i+2]}:{q[i+1]}','| 통째로(뒤에 물어 배운 상자를 물려받음)',z[1],f'{time.time()-t:.1f}초 가까움 {z[k+1]}:{z[k+2]}',dict(r9))
w.close()
