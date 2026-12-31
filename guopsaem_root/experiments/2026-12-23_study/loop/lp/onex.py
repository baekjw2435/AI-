"""onex.py 이름 바탕 길목 : 그 길목의 답을 본 계산기(갈라진 것)에 묻고, 답 상자가 기대는 모든 상자를 처음부터 /dev/shm/one<길목>.ck 로 적는다. ckpipe.py 로 따로 검사하기 위한 것. 검사 명령에 넣을 '쓴 단어'도 적는다"""
import sys,os,threading,time; X0_=int(sys.argv[3]); sys.argv=['amp3.py',sys.argv[1],sys.argv[2],'1','1']; s_=open('lp/pclimb.py').read(); s_=s_[:s_.index("Z=[x for x in range(n0)")].replace("A,BN,NM,LM=sys.argv[1:5]; sys.argv=['amp3.py',A,BN,NM,LM]; ",""); exec(s_)
x=X0_; b=pre+[int(t) for t in path(x)]; y=int(Y[x]); w.write(f"-60 {y} {len(b)} {' '.join(map(str,b))} 0 5 20000\n"); w.flush(); q=r.readline().split(); print(Sy[y],q[:4],flush=True); f=f'/dev/shm/one{x}.ck'
if q[0] not in 'WL': sys.exit(1)
def watch():
    while True:
        time.sleep(1)
        if os.path.exists(f) and os.path.getsize(f)>2.2e9: print('너무 큼',flush=True); os._exit(3)
threading.Thread(target=watch,daemon=True).start(); t=time.time(); w.write(f'-64 {f} 1 {q[2]}\n'); w.flush(); print(r.readline().split(),os.path.getsize(f)//2**20,'MB',f'{time.time()-t:.0f}초',flush=True)
import collections; c=collections.Counter(); U=[]
for g in [g for g in b if nm(g)!='늠급']: U.append(e.g[g][c[g]]); c[g]+=1
open(f'lp/one{x}.sh','w').write(f"python3 lp/ckpipe.py one{x} {Sy[y]} {q[0]} '{','.join(U)}' '늠급'\n"); w.close()
