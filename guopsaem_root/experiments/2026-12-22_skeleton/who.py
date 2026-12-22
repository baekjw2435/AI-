import multiprocessing as mp
from sub17 import *
def job(a):
    k,x,secs=a; W=sub(k); m=ModelV3('\n'.join(W).encode(),len(W)); v,c,_=m.position({'initial_syllable':'면','history':[x]}); c2,s=m.normalize(v,c)
    if s!=-1: return k,x,'LW'[s],''
    o=subprocess.run(['./t8',str(secs),'20000000','16','80'],input=text(m,v,c2),capture_output=True,text=True).stdout.strip(); return k,x,o[:90].replace('1000000000','INF')
if __name__=='__main__':
    J=[(k,x,7) for k in (48,60) for x in '면겅 면긍 면대칭 면벚 면사포구름 면억 면역첩 면쟁 면접시험 면착 면혜 면회객'.split()]
    with mp.Pool(3) as p:
        for r in p.imap(job,J): print(*r,flush=True)
