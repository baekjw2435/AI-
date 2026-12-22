import subprocess,random,collections
from facts2 import conv
D=open('dict.txt').read().split(); FW=[w for w in D if w[0]=='면']
NM={'사':'면사포구름','첩':'면역첩','험':'면접시험','객':'면회객'}; nm=lambda x: x if len(x)>2 or x[0]=='면' else NM.get(x,'면'+x)
KEEP=['겅','긍','대칭','벚','억','쟁','착','혜','사','첩','험','객']
def ref(qs,secs,bits=22,exe='./ref',env=None):
    """qs: (syl, kept first words list, used words)"""
    s='\n'.join(f"{a} * {' '.join(dict.fromkeys(list(u)+([] if b is None else [w for w in FW if w not in {nm(x) for x in b}])))}" for a,b,u in qs)+'\n'
    import os
    o=subprocess.run([exe,'dict.txt',str(secs),str(bits)],input=s,capture_output=True,text=True,env=dict(os.environ,**(env or {}))).stdout.split('\n')
    return [x for x in o if x]
