"""red0.py 초 글자 쓴단어,..|- [이름표 자리 단어들] : 이름표로 줄인 판에서 자리 하나를 풀어 본다"""
import sys,subprocess,time,os
sys.path[:0]=['/tmp/claude-0/s/277957607726/scratchpad/think/c']; from clo2 import *
sec=sys.argv[1]; y=ix[sys.argv[2]]; u=[gi[w] for w in sys.argv[3].split(',') if w!='-']; opt=os.environ.get('OPT','').split(); a=[max(0,x) for x in AV]
for g in u: a[g]-=1
lab,leak,R=closure2(a,y); X=[g for g in range(N) if a[g]>0 and lab[last[g]] is True and last[g]!=y]; live=[z for z in R if lab[z] is None]
nw=sum(a[g] for g in range(N) if a[g]>0 and lab[last[g]] is not True and any(s in R and (lab[s] is None or s==y) for s in src[g])); print('이름표 W',sum(l is True for l in lab),'L',''.join(SL[i] for i in range(NS) if lab[i] is False),'샛길',leak,'산 글자',len(live),'단어',nw,'지금 글자 이름표',lab[y],flush=True); print('산:',''.join(SL[z] for z in live))
p=subprocess.Popen(['./lp/coreP6n',sec,'8','3000','2'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
p.stdin.write(f'{NS} {N}\n'+''.join(f"{len(src[g])} {' '.join(map(str,src[g]))} {last[g]} {len(G[g])} {max(0,AV[g])}\n" for g in range(N)))
q=u+[g for g in X for _ in range(a[g])]; t=time.time(); p.stdin.write(f"{y} {len(q)} {' '.join(map(str,q))}\n"); p.stdin.flush(); print(p.stdout.readline().strip()[:80],f'{time.time()-t:.1f}초'); p.kill()
