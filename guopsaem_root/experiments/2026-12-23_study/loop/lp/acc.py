import sys,json,time; sys.path[:0]=['lp','cross']; from naive import *; import subprocess
class EV:
    def __init__(s,U0,md='1'):
        s.AL=[w for w in W if w not in set(U0)]; s.AI={w:i for i,w in enumerate(s.AL)}; s.IX={x:i for i,x in enumerate(Sy)}
        s.p=subprocess.Popen(['lp/evq',md],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True); s.p.stdin.write(f'{len(Sy)} {len(s.AL)}\n'+'\n'.join(f"{len(x)} {' '.join(str(s.IX[y]) for y in x)} {s.IX[w[-1]]}" for w in s.AL for x in [[y for y in Sy if y in acc[w]]])+'\n'); s.p.stdin.flush()
    def __call__(s,us):
        u=[s.AI[w] for w in us if w in s.AI]; s.p.stdin.write(f"{len(u)} {' '.join(map(str,u))}\n"); s.p.stdin.flush(); l=s.p.stdout.readline().strip(); return {y:(None if c=='?' else c) for y,c in zip(Sy,l)}
    def look(s,us,y,d):
        u=[s.AI[w] for w in us if w in s.AI]; s.p.stdin.write(f"-1 {s.IX[y]} {d} {len(u)} {' '.join(map(str,u))}\n"); s.p.stdin.flush(); return {'1':'W','0':'L','-1':None}[s.p.stdout.readline().strip()]
if __name__=='__main__':
    U0=NM+G+['꾼둑꾼둑']; T={l.split()[0]:l.split()[1] for l in open('lp/nk.q').read().split('\n') if l}; D=[json.loads(l) for l in open('lp/dep1.jsonl')]; D=[x for x in D if x[1]!='?']
    for md in '01':
        e=EV(U0,md)
        for d in (0,1,2):
            t0=time.time(); bad=[]; q=0; n=0
            for y,v in T.items():
                r=e.look([],y,d); n+=1; q+=r is None
                if r and r!=v: bad.append(y+v)
            b2=0; q2=0; n2=0; ex=[]
            for z,v,u in D:
                if time.time()-t0>14: break
                r=e.look(u,z,d); n2+=1; q2+=r is None
                if r and r!=v: b2+=1; ex.append(z+v)
            print('판별',md,'앞보기',d,'| 온전한 판',n,'틀림',len(bad),bad[:12],'모름',q,'| 작은 판',n2,'틀림',b2,collections.Counter(ex).most_common(6),'모름',q2,'%.1f초'%(time.time()-t0),flush=True)
