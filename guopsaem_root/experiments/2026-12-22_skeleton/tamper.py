import random; from check7 import *
W=grow.sub(32); m=ModelV3('\n'.join(W).encode(),len(W)); v,c,_=m.position({'initial_syllable':'면','history':[]}); c2,x=m.normalize(v,c); gs=[g for g in range(len(m.edges)) if c2[g]]
subprocess.run(['./t6','10','9000000','16','80','pf_t.txt'],input=text(m,v,c2),capture_output=True,text=True); L=open('pf_t.txt').read().splitlines(); rng=random.Random(5)
res={'refused':0,'same answer accepted':0,'WRONG answer accepted':0}
for _ in range(400):
    M=list(L); i=rng.randrange(1,len(M)); x=M[i].split(); r=rng.random()
    if x[1]=='W':
        if r<.5: x[2]=str(rng.randrange(len(gs)))
        else: x[3]=str(rng.choice(L[1:]).split()[0])
    else:
        if len(x)<4: continue
        j=rng.randrange(3,len(x),2)
        if r<.5: del x[j:j+2]
        else: x[j+1]=str(rng.choice(L[1:]).split()[0])
    M[i]=' '.join(x); open('pf_t2.txt','w').write('\n'.join(M))
    try: a=check(m,v,c,'pf_t2.txt',gs)[0]; res['same answer accepted' if a=='L' else 'WRONG answer accepted']+=1
    except (Bad,KeyError,IndexError): res['refused']+=1
print(res)
# false claim: flip the start: claim a W syllable's proof for another start
