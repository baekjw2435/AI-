"""redl.py 초 규칙(0|2) 막을끝글자|단어,.. [글자] [쓴단어] : 줄인 처음 판에서 고리 규칙을 끄거나 켜고 풀어 본다"""
import sys,subprocess,time,os
sys.path[:0]=['/tmp/claude-0/s/277957607726/scratchpad/think/c']; from clo2 import *
sec,lem,bl=sys.argv[1:4]; y=ix[sys.argv[4] if len(sys.argv)>4 else '면']; u=[gi[w] for w in sys.argv[5].split(',')] if len(sys.argv)>5 else []
a=[max(0,x) for x in AV]; lab,leak,R=closure2(a,ix['면'])
b=[0 if lab[last[g]] is True and last[g]!=ix['면'] else a[g] for g in range(N)]
for w in bl.split(','):
    if len(w)>1: b[gi[w]]=0
    elif w!='-': b=[0 if SL[last[g]]==w else b[g] for g in range(N)]
p=subprocess.Popen(['./lp/coreP6n',sec,'8','3000',lem],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
p.stdin.write(f'{NS} {N}\n'+''.join(f"{len(src[g])} {' '.join(map(str,src[g]))} {last[g]} {len(G[g])} {b[g]}\n" for g in range(N)))
t=time.time(); p.stdin.write(f"{y} {len(u)} {' '.join(map(str,u))}\n"); p.stdin.flush(); print('규칙',lem,'막음',bl,p.stdout.readline().strip()[:70],f'{time.time()-t:.1f}초',flush=True); p.kill()
