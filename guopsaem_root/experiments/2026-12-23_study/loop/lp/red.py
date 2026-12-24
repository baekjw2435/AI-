"""red.py 초 [몇개] : 막힌 자리 목록(lp/d3.stuck.keep)을, 이름표로 진다고 정해진 글자·단어를 지운 작은 판에서 풀어 본다"""
import sys,subprocess,time,collections,os
sys.path[:0]=['/tmp/claude-0/s/277957607726/scratchpad/think/c']; from clo2 import *
sec=float(sys.argv[1]); K=int(sys.argv[2]) if len(sys.argv)>2 else 999; T=float(sys.argv[3]) if len(sys.argv)>3 else 50
print({w:AV[gi[w]] for w in ('팡청현','춤가락','학산꽝','둑지꽝','면억')})
p=subprocess.Popen(['nice','-n','3','./lp/coreP6n',str(sec),'6','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
p.stdin.write(f'{NS} {N}\n'+''.join(f"{len(src[g])} {' '.join(map(str,src[g]))} {last[g]} {len(G[g])} {max(0,AV[g])}\n" for g in range(N)))
c=collections.Counter(); t0=time.time(); bad=[]; L=[l.split() for l in open('lp/d3.stuck.keep')]; import random; random.seed(1); random.shuffle(L)
for yr,pt in L[:K]:
    if time.time()-t0>T: break
    y,r=ix[yr[0]],yr[1]; a=[max(0,x) for x in AV]; u=[gi[w] for w in pt.split(',')]
    for g in u: a[g]-=1
    t=time.time(); lab,leak,R=closure2(a,y); t1=time.time()-t; X=[g for g in range(N) if a[g]>0 and lab[last[g]] is True and last[g]!=y]
    live=[z for z in R if lab[z] is None]; nw=sum(a[g] for g in range(N) if a[g]>0 and lab[last[g]] is not True and any(s in R and (lab[s] is None or s==y) for s in src[g]))
    if lab[y] is not None: c['이름표',yr[0],r,'WL'[not lab[y]],'샛길' if leak else '']+=1; continue
    q=u+[g for g in X for _ in range(a[g])]; t=time.time(); p.stdin.write(f"{y} {len(q)} {' '.join(map(str,q))}\n"); p.stdin.flush(); s=p.stdout.readline().split()[0]; dt=time.time()-t
    c['풀이',yr[0],r,s]+=1
    if s=='?': bad.append((yr,pt[-60:],len(live),nw))
    if len(sys.argv)>4: print(yr,s,f'{dt:.1f}초 이름표 {t1*1000:.0f}ms 산 글자 {len(live)} 단어 {nw}',pt[-50:])
p.kill(); tot=sum(c.values()); print(tot,'자리',f'{time.time()-t0:.0f}초'); 
k=collections.Counter()
for z,v in c.items(): k[(z[0],'맞음' if z[3]==z[2] else z[3])+((z[4],) if len(z)>4 else ())]+=v
print(k); print(bad[:12])
