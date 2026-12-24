"""look.py 증명서 도는이름 : 표준입력 '글자 쓴단어,..' 자리의 수마다 도는 계산의 묶음에 이미 답이 있는지 본다(메모리를 거의 안 쓴다). 모르는 수는 '모름'"""
import sys,mmap,struct,pickle,os
import numpy as np
c,n=sys.argv[1:3]; Z=pickle.load(open(f'lp/{c}.av.pkl','rb')); SL,G,gi=Z['SL'],Z['g'],Z['gi']; ix={x:i for i,x in enumerate(SL)}; qs=[]; ys=set()
for l in sys.stdin:
    a=l.split()
    if not a: continue
    av=list(Z['av'])
    for w in (a[1].split(',') if len(a)>1 else []): av[gi[w]]-=1
    y=ix[a[0]]; mv=[g for g in range(len(G)) if av[g]>0 and y in Z['src'][g]]; qs.append((l.strip(),y,av,mv)); ys.add(y); ys|={ix[G[g][0][-1]] for g in mv}
fd=os.open(f'/dev/shm/{n}.lib',os.O_RDONLY); m=mmap.mmap(fd,0,prot=mmap.PROT_READ); e=8+0; e=64+4*struct.unpack('<Q',m[0:8])[0]; o=64; T={y:([],[],[]) for y in ys}; H=struct.Struct('<3I')
while o<e:
    i,yr,k=H.unpack_from(m,o); t=T.get(yr&0xffff)
    if t: t[0].append(o+12); t[1].append(k); t[2].append(yr>>16)
    o+=12+4*k
def val(y,av):
    a=np.array(av,dtype=np.int16); r=''
    for o,k,s in zip(*T[y]):
        if s and 'W' in r or not s and 'L' in r: continue
        x=np.frombuffer(m,dtype='<u4',count=k,offset=o); v=a[x&0xffff]
        if (v>=(x>>16&255)).all() and (v<=(x>>24)).all(): r+='LW'[s]; break
    return r or '?'
for l,y,av,mv in qs:
    w={}; 
    for g in mv: b=list(av); b[g]-=1; w.setdefault(val(ix[G[g][0][-1]],b),[]).append(G[g][0])
    print('==',l.replace(',',' '),':',val(y,av)); print('   이기는 수',' '.join(w.get('L',[])),'| 모름',' '.join(w.get('?',[])),'| 지는 수',len(w.get('W',[])),' '.join(w.get('W',[]))[:120])
