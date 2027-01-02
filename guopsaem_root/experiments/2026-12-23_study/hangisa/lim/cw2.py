# 기록된 판을 확실히 되찾는다: 같은 씨앗으로 만든 판 가운데 온전히 풀 때 본 자리 수까지 같은 것만 쓴다. 그 판을 지금 계산기로 푼다
from lim2 import *; import re,time; kind,sd=sys.argv[1],int(sys.argv[2]); D=hangisa() if kind=='han' else gue(); E=len(D.TY); rnd=random.Random(sd*1000+7+(kind=='gue')); SY=[s for s in D.T if len(D.T[s])>=2]; B=[]
for _ in range(300): od=list(range(E)); rnd.shuffle(od); s=rnd.choice(SY) if kind=='han' or rnd.random()<.6 else '면'; B.append((s,od))
out=open(f'cx_{kind}_{sd}.js','w'); p=0; miss=0
for l in open(f'em_{kind}_{sd}.js'):
    r=json.loads(l); hit=None
    for q in range(p,min(p+60,300)):
        if B[q][0]!=r['s']: continue
        on=set(B[q][1][:r['n']]); a=go(D,r['s'],0,[1]*E,on,0,6)
        if a['답']==r['full']['답'] and a['자리']==r['full']['자리']: hit=q; break
    if hit is None: miss+=1; continue
    p=hit; W=[w for j in on for w in D.G[D.TY[j]]]; e=A.Eng(W,{k:D.H[k] for k in D.SY},1); z=subprocess.run([A.build('coreW'),'10','8','3000','2'],input=e.inp+f"-2 10\n{e.ix[r['s']]} 0 \n",capture_output=True,text=True).stdout.split(); sec=[x for x in z if re.fullmatch(r'[\d.]+s',x)][-1]
    out.write(json.dumps([kind,sd,r['s'],r['n'],z[0],int(z[z.index('nodes')+1]),float(sec[:-1]),r['full']['답'],hit],ensure_ascii=False)+'\n'); out.flush()
print(kind,sd,'못 찾은 판',miss)
