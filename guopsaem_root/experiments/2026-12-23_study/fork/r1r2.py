"""route 쟁봉틀: positions R1 (after 틀톱, B at 톱), R2 (after 틀기름 늠름 늠균, B at 균) and T0 (A at 틀), ladder over kept 늠/틀 words"""
from gk import *
from rob import EX
tot=float(sys.argv[1]); lim=float(sys.argv[2]); k=K(tot=tot,tt=18); LOG=[]; H='긍휼 휼방지쟁 쟁봉틀'.split(); base=REMX('객')+P1('험')+H
LN={'R1':['틀톱'],'R2':['틀기름','늠름','늠균'],'T0':[]}; done=collections.defaultdict(list) if 'collections' in globals() else None
import collections; done=collections.defaultdict(list); T0=time.time()
for c in sys.argv[4].split(','):
    if c!='-':
        k.load(c); LOG+=[(l.split()[0],l.split()[2:]) for l in open(c+'.q')]
for sp in sys.argv[3].split(';'):
    r_,b=sp.split(':'); U0=base+LN[r_]; ex=[w for w in EX(b) if w not in U0]; U=U0+ex; y=U0[-1][-1]
    if any(set(d)<=set(ex) and set(d)==set(ex) for d in done[r_]): continue
    pv=[d for d in done[r_] if set(ex)<=set(d)]; pv=min(pv,key=len) if pv else None
    r=k.stage(U,y,pre=6,lim=lim,prev=U0+pv if pv is not None else None,tags=sp,use_easy=False,per0=0.4)
    if r!='?': done[r_].append(ex); LOG.append((y,U))
    else:
        o={w:k.ask(U+[w],w[-1],0.5) for w in opts(y,U)}; k.say('  children',' '.join(a+':'+b for a,b in o.items() if b!='W'))
    if len(LOG)%4==0 and LOG: k.save(LOG,f'rr_{os.getpid()}')
k.save(LOG,f'rr_{os.getpid()}'); k.say('END')
