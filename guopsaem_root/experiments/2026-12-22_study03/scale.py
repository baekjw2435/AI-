import sys; x=sys.argv[1]; secs=sys.argv[2]; PB=sys.argv[3]; ks=list(map(int,sys.argv[4:])); sys.argv=['x']
from subs import sub; from dead2 import reduce; from cmp import *
for k in ks:
    W=[w for w in sub(k) if w!=x]; v,W2,_=reduce(W,x[-1])
    if v!='?': print(x,k,v); continue
    m=ModelV3('\n'.join(W2).encode(),len(W2)); s,c,_=m.position({'initial_syllable':x[-1],'history':[]}); c,st=m.normalize(s,c)
    o='LW'[st] if st!=-1 else subprocess.run(['./t10',secs,'14000000','16','80','/dev/null',PB],input=text(m,s,c),capture_output=True,text=True).stdout.strip().split(' | ')[0]
    print(x,'음절',k,'단어',len(W),'->',len(W2),o[:95],flush=True)
    if o[0]=='?': break
