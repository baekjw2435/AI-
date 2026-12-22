import sys
import multiprocessing as mp
from check8 import *
F=open('dict.txt').read().split(); M=ModelV3('\n'.join(F).encode(),len(F))
from verify_v3 import conv
def job(a):
    h,secs=a; v,c,_=M.position({'initial_syllable':'면','history':h}); c2,s=M.normalize(v,c)
    if s!=-1: return h[-1],'받은 사람 '+'패승'[s],''
    o=subprocess.run(['./t8',str(secs),'30000000','16','80'],input=text(M,v,c2),capture_output=True,text=True).stdout.strip(); return h[-1],o[:80].replace('1000000000','INF')
if __name__=='__main__':
    secs=int(sys.argv[1]); J=[]
    for h in (['면벨벳','벳짚','짚홰'],['면벨벳','벳짚','짚뽈']):
        J+=[(h+[w],secs) for w in F if w[0]==h[-1][-1] and w not in h]
    print(len(J),flush=True)
    with mp.Pool(2) as p:
        for r in p.imap(job,J): print(*r,flush=True)
