"""smk.py 증명 초 씨 몇개 막은단어,.. : 증명의 지는 자리 가운데 ~꽝 단어를 둘 수 있는 곳을 뽑아, 그 단어 뒤 꽝꽝·꽝쇄까지 쓴 쇄(꽝을 받은 쪽 차례)가 이기는지, 안 되면 꽝쇄만 쓴 쇄(상대 차례)가 지는지 묻는다"""
import sys,os,time,random
cert,T_,sd,nn,BL=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),[w for w in sys.argv[5].split(',') if w]
sys.argv=['x','smk'+str(sd),'1',cert,'1','zz','lp/root17.txt']
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
pf=parse(cert); K8='멩꽝,푼체꽝,학산꽝,꿍꽝,꿍꽝꿍꽝,또꼬냥꽝,또꼬망꽝'.split(','); pth={0:()}; q=[0]
for b in q:
    k=pf.KD[b]
    for g,c in zip(k[::2],k[1::2]):
        if c not in pth: pth[c]=pth[b]+(g,); q.append(c)
S=list(B.S); src={'학':['학산꽝'],'푼':['푼체꽝'],'멩':['멩꽝'],'꿍':['꿍꽝','꿍꽝꿍꽝'],'또':['또꼬냥꽝','또꼬망꽝']}
L=[b for b in q if pf.R[b] in (0,2) and S[pf.Y[b]] in src]; cn=collections.Counter(S[pf.Y[b]] for b in L); P('뿌리',S[pf.Y[0]],pf.R[0],'~꽝을 둘 수 있는 지는 자리',len(L),dict(cn))
random.seed(sd); by=collections.defaultdict(list); [by[len(pth[b])//6].append(b) for b in L]; P({k*6:len(v) for k,v in sorted(by.items())})
OFF=0; EXT=Proof(); EXT.Y=[];EXT.R=[];EXT.CS=[];EXT.KD=[]; C=Cores(EXT,[]); p=C.E[0].p; tot=collections.Counter(); n1=[]
def ask(y,ids,t): p.stdin.write(f'-2 {t}\n{B.ix[y]} {len(ids)} {" ".join(map(str,ids))}\n'); p.stdin.flush(); return p.stdout.readline()[0]
for i in range(nn):
    b=random.choice(by[random.choice(list(by))]); y=S[pf.Y[b]]; w=random.choice(src[y]); ids=[gi[x] for x in BL]+list(pth[b])+[gi[w],gi['꽝쇄']]
    if max(collections.Counter(ids).values())>1 and any(c>len(G[g]) for g,c in collections.Counter(ids).items()): continue
    t=time.time(); v2=ask('쇄',ids+[gi['꽝꽝']],T_); v1='-'
    if v2!='W': v1=ask('쇄',ids,T_)
    tot[(v2,v1)]+=1; P(y,w,len(pth[b]),'꽝꽝·꽝쇄 뒤',v2,'꽝쇄만',v1,f'{time.time()-t:.1f}초')
P(tot); C.stop()
