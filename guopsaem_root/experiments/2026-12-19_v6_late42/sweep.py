import json, subprocess, sys, itertools
from concurrent.futures import ThreadPoolExecutor
S='/home/user/AI-/.work/measure/solver_v5'
G='/home/user/AI-/.work/game1218/'
pos={'첩섭':G+'late/m26_첩_첩섭/in.txt','섭벽':G+'late/m28_섭_섭벽/in.txt','면역첩':G+'late/m24_면_면역첩/in.txt',
     '면흉':G+'late/m24_면_면흉/in.txt','면회객':G+'late/m24_면_면회객/in.txt'}
cfgs=[a.split() for a in sys.argv[1].split(';')]
cap=sys.argv[2] if len(sys.argv)>2 else '30'
def run(job):
    n,c=job
    r=subprocess.run([S,pos[n],'--seconds',cap,'--tt-mb','256','--threads','1']+c,capture_output=True,text=True)
    j=json.loads(r.stdout.strip().split('\n')[-1])
    return n,' '.join(c) or 'default',j['result'],round(j['seconds'],2),j['mid_calls']
jobs=list(itertools.product(pos,cfgs))
with ThreadPoolExecutor(3) as ex:
    for row in ex.map(run,jobs): print(*row,sep='\t',flush=True)
