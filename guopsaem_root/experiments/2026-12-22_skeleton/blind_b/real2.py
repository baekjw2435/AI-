from g import *
from casc2 import cascade2
import g
for w in [None]+moves('면'):
    log=[]; ws={x:(x[0],x[-1]) for x in W if x!=w}; s=w[-1] if w else '면'
    x,al,st=cascade2(ws,s,g.starts,log)
    print(w,'receiver of',s,x,'alive',len(al),'L:',[k for k in st if st[k]=='L'],'W:',len([k for k in st if st[k]=='W']))
    if w is None or w=='면벨벳': print('  ',[l for l in log if l[0]!='del'])
