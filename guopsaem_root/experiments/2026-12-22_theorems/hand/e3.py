from sv import *
import time
G={'꾼둑','꾼둑꾼둑','둑슨','둑지꽝','슨몽','꽝꽝','꽝쇄'}
def inp(W,s):
    M=ModelV3(('\n'.join(sorted(W))+'\n').encode(),len(W)); v,c,_=M.position({'initial_syllable':s,'history':[]}); return M.numeric_input(v,c)
def run(jobs,flag,cap,to=10):
    try: r=subprocess.run(['./t1',str(flag),str(cap)],input=b''.join(jobs),capture_output=True,timeout=to); return r.stdout.decode().split('\n')
    except subprocess.TimeoutExpired as e: return ((e.stdout or b'').decode()+'timeout').split('\n')
if __name__=='__main__':
    for k in (20,24):
        W=load(k); S=sorted({w[0] for w in W})
        J=[inp(W,s) for s in S]
        for fl in (0,1):
            t=time.time(); o=run(J,fl,200000); print(k,'flag',fl,round(time.time()-t,1)); print('  '+' | '.join(s+' '+x for s,x in zip(S,o)))
