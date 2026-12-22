import sys; sys.argv=['x']
from skeltest import *
def cj(seed):
    rng=random.Random(seed*13+5); n,pool=rng.choice(((22,60),(30,100),(40,160))); S=set(rng.sample(top[:pool],n)); W=[w for w in F if w[0] in S and w[-1] in S]; out=[]
    if len(W)<60: return out
    m=ModelV3('\n'.join(W).encode(),len(W))
    for s in sorted({w[-1] for w in W}):
        v,c,_=m.position({'initial_syllable':s,'history':[]}); c2,st=m.normalize(v,c)
        if st!=-1 or skeleton(W,s,1)[0]!='L': continue
        try: tr=subprocess.run(['./t8','1','2000000','16','80'],input=text(m,v,c2),capture_output=True,text=True,timeout=3).stdout.split()
        except subprocess.TimeoutExpired: continue
        if not tr or tr[0]=='?' or tr[1]=='static': continue
        r=[]
        for style in ('0','1'):
            o=subprocess.run(['./play','300',style,'3','2'],input=text(m,v,c2),capture_output=True,text=True).stdout
            if 'games' not in o: break
            g=int(o.split('games ')[1].split()[0]); b=int(o.split('B wins ')[1].split()[0]); r.append(b/max(g,1))
        if len(r)==2: out.append((tr[0],len(W),s,*r))
    return out
if __name__=='__main__':
    t=time.time(); R=[]
    with mp.Pool(2) as p:
        for o in p.imap_unordered(cj,range(100000)):
            R+=o
            if time.time()-t>50: p.terminate(); break
    for tr in 'LW':
        for i,nm in ((3,'random A'),(4,'hostile A')):
            x=sorted(r[i] for r in R if r[0]==tr)
            if x: print('truth',tr,nm,'n',len(x),'share of games B finishes: median %.2f, lowest %.2f, quarter %.2f, highest %.2f'%(x[len(x)//2],x[0],x[len(x)//4],x[-1]),'| >=0.89:',sum(y>=.89 for y in x))
