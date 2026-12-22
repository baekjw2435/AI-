"""triples from the start with EXTRA words pre-used: gate composition, all with boxes. trip.py 'extra' '객긍험,객혜험,..' tot"""
from rob import *; import dumpq
ex=[]; tot=float(sys.argv[3]); L=mk(tt=18,certs=os.environ.get('CERTS','w1').split(',')); S=list(L.b.S); T=time.time(); LOG=[]; TAB={}
def ask(U,y,t):
    U=list(dict.fromkeys(U)); L.sett(t); r=L.ask2(U,y)
    if r!='?': LOG.append((L.id(),y,U,int(r=='W')))
    return r
FL={'긍':['긍휼','휼방지쟁'],'혜':['혜휼','휼방지쟁'],'쟁':[]}
def walk(X,pre,first,line,t=1.5):
    out=[]
    for i in range(len(line),-1,-1):
        if i==0: U,y=REMX(X+[first]),'면'
        else: U,y=REMX(X),line[i-1][-1]
        out.append(y+ask(U+pre+ex+line[:i],y,t))
    return out
def pair(X,pre,t=1.0):
    U=REMX(X)+pre+ex; r=ask(U,'면',0.5)
    if r!='?': return r
    if '객' in X:
        o=[c for c in X if c!='객'][0]
        if o in FL and not set(FL[o])&set(pre):
            ln=FL[o]+LONG+['뚱보균','균핵균','균탁','탁객','객객']; w=walk(['객'],pre,o,ln) if not set(ln)&set(ex) else ['x?']; r=w[-1][-1]
            if r!='?': return r
    return ask(U,'면',t)
import itertools as it
for EXW,Xs in it.product(sys.argv[1].split(','),sys.argv[2].split(',')):
    ex=EXW.split()
    if time.time()-T>tot: break
    X=list(Xs); t0=time.time(); note=[]
    for z in X:
        if z=='첩': note.append('B at 첩:'+ask(REMX([c for c in X if c!=z])+ex,'첩',1)); continue
        Y=[c for c in X if c!=z]; a=pair(Y,P1(z)); g=GK[z]+['꾼둑','둑슨','슨몽','몽탄면']; note.append(f'{"".join(Y)}@{z}={a}')
        for i in range(len(g)-1,0,-1): ask(REMX(Y)+ex+g[:i],g[i-1][-1],1)
        if z in '긍혜': note.append('휼형:'+pair(Y,[g[0],'휼형','형성면'],4)); ask(REMX(Y)+ex+[g[0],'휼형'],'형',1); ask(REMX(Y)+ex+[g[0]],'휼',1)
        note.append(f'after 면{z} B:'+ask(REMX(Y)+ex,nm(z)[-1],1.5))
    r=ask(REMX(X)+ex,'면',1); TAB.setdefault(Xs,{})[EXW]=r; print(f'{time.time()-T:4.0f} {Xs} + {ex} = {r} |',' '.join(note),flush=True)
print('TABLE')
for k,v in TAB.items(): print(k,'L:',' '.join(w for w in v if v[w]=='L'),'| ?:',' '.join(w for w in v if v[w]=='?'),'| W:',' '.join(w for w in v if v[w]=='W'))
n=f'tr_{os.getpid()}'; dumpq.save(L,LOG,n); print('cert',n,len(LOG),cert.check(F,[ws for _,ws in L.b.g],L.b.S,n+'.cert',None,None,None,conv,LOG),'%.0f'%(time.time()-T))
