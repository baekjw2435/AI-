"""obl.py 증명 표본수 씨 : 증명 나무를 무작위로 내려가며(이기는 쪽은 증명의 수, 지는 쪽은 아무 수) 지는 쪽이 둑으로 가는 단어를 낼 수 있는 자리를 모은다. 그 자리에서 둑슨 슨몽 뒤 몽 판의 크기를 잰다"""
import subprocess,sys,random,collections,pickle,os; sys.path.insert(0,'lp'); from red10 import *
n,K,sd=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rnd=random.Random(sd)
S=open(f'lp/{n}.syl').read().split(); G=[l.split() for l in open(f'lp/{n}.grp')]; q=open(f'lp/{n}.q').read().split(); blk=set(q[2:])
R={}
for l in subprocess.Popen(f'xz -dc lp/{n}.cert.xz',shell=True,stdout=subprocess.PIPE,text=True).stdout:
    h,k=l.split('|'); f=h.split(); R[int(f[0])]=(S[int(f[1])],int(f[2]),[(int(a),int(b)) for a,b in (t.split(',') for t in k.split())])
DU=[w for w in D if w[-1]=='둑']; DS={s:[w for w in out[s] if w in DU] for s in out}; found=collections.OrderedDict(); steps=0; kinds=collections.Counter(); term=collections.Counter()
for _ in range(K):
    b=0; path=[]; used=set()
    while True:
        y,r,k=R[b]; steps+=1
        if r==0 and DS.get(y):
            a=[w for w in DS[y] if w not in used]
            if a: kinds[y]+=1; found.setdefault((y,tuple(sorted(path))),(path[:],a[0]))
        if not k: term[y+'LW'[r]]+=1; break
        g,c=rnd.choice(k) if r==0 else rnd.choice(k)
        w=[x for x in G[g] if x not in used and x not in blk]
        if not w: break
        path.append(w[0]); used.add(w[0]); b=c
print('표본',K,'걸음',steps,'둑을 줄 수 있는 자리',len(found),dict(kinds)); print('끝난 자리',term.most_common(12))
R2=[]
for (y,_),(p,w) in list(found.items())[:40]:
    b=red4('몽',p+[w,'둑슨','슨몽'],{'꽝':'W'}); R2.append((len(b['words']),len(p),b['ans'],y,w,p))
R2.sort(key=lambda x:x[0])
for x in R2[:6]+R2[len(R2)//2:len(R2)//2+3]+R2[-3:]: print(x[0],'쓴',x[1],'답',x[2],x[3],x[4],' '.join(x[5])[:160])
pickle.dump(list(found.values()),open('lp/obl.pkl','wb'))
