import sys,collections,random,time
sys.argv=['x','zg1','1','pb6','1','zz','lp/root17.txt']
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
S=list(B.S); L=[]
for l in open('lp/cb.log',errors='ignore'):
    if l.startswith('긴 '):
        f=l.split(); L.append((S[int(f[1])],f[2],[int(x) for x in f[4].split(',') if x]))
OFF=0; EXT=Proof(); EXT.Y=[];EXT.R=[];EXT.CS=[];EXT.KD=[]; C=Cores(EXT,[]); p=C.E[0].p
def ask(y,ids,t):
    p.stdin.write(f'-2 {t}\n{B.ix[y]} {len(ids)} {" ".join(map(str,ids))}\n'); p.stdin.flush(); r=p.stdout.readline(); return r[0],r.split(' boxes ')[1].split()[0]
random.seed(2); Q=random.sample([x for x in L if x[1]=='?'],24); W=lambda a:[gi[w] for w in a.split()]
line={'몽':'몽꾼 꾼둑 둑슨 슨몽','춤':'춤꾼 꾼둑 둑슨 슨몽','슨':'슨몽'}; tot=collections.Counter()
for y,r,ids in Q:
    ids=ids+W(line[y]); o=[]
    a=ids+W('몽둥이춤 춤가락 낙타사슴 슴뻑'); t=time.time(); v=ask('뻑',a,1.0); o.append(('뻑',v[0],round(time.time()-t,2)))
    t=time.time(); v2=ask('락',ids+W('몽둥이춤 춤가락'),1.0); o.append(('락',v2[0],round(time.time()-t,2)))
    t=time.time(); v3=ask('몽',ids,1.0); o.append(('몽',v3[0],round(time.time()-t,2)))
    t=time.time(); v4=ask(y,ids[:-len(line[y].split())],1.0); o.append((y+'(원래)',v4[0],round(time.time()-t,2))); tot[tuple(x[1] for x in o)]+=1; print(y,len(ids),o,flush=True)
print(tot); C.stop()
