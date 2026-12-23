"""때울 상자마다: 면착 1, 길 단어 1인 자리 전체를 풀이기 답의 상자로 덮는다(모자란 쪽을 쪼개며)."""
import sys,random; from hub6 import *; import dumpq
k,n,tot,mx=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
C=Climb('./core','LIVE 900000',tt=8); C.vb=0; L=C.L; G=[l.split() for l in open('ck/n9b.grp')]; Y=open('ck/n9b.syl').read().split(); g=L.b.gi; assert [ws for _,ws in L.b.g]==G
ids=[int(x) for x in open('ck/patch')]; ids=ids[:mx] if mx>0 else ids; ids=set(ids[k::n]); B={}
for l in open('ck/n9b.cert'):
    i=int(l.split(None,1)[0])
    if i in ids: B[i]=l.partition('|')[0].split()
D2=[g[w] for w in '착샷 샷웰 웰링턴 턴불청'.split()]; CH=g['면착']; CM=g['청기면']; IJ=g['잇짚']; T0=time.time(); cap=[len(x) for x in G]; c=collections.Counter(); nq=0; done=0; bad=[]; nb=collections.Counter()
def box(): 
    s=L.last.split(' rootbox')[1]; return [tuple(map(int,t.split(','))) for t in s.split(':',1)[1].split()]
for i,a in B.items():
    if time.time()-T0>tot: break
    y=Y[int(a[1])]; want='LW'[int(a[2])]; lo=[0]*len(G); hi=cap[:]
    for t in a[4:]:
        q,l,h=map(int,t.split(',')); lo[q]=max(lo[q],l); hi[q]=min(hi[q],h) if h>=0 else hi[q]
    for q in D2+[CH,IJ]: lo[q]=hi[q]=1
    lo[CM]=max(lo[CM],8); st=[(lo,hi)]; cnt=0; ok=True
    while st:
        lo,hi=st.pop(); cnt+=1
        if cnt>60: ok=False; c['너무 쪼개짐']+=1; break
        u=[]
        for q in range(len(G)): u+=G[q][:cap[q]-hi[q]]
        L.sett(1.5); r=L.ask2(u,y); nq+=1
        if r!=want: ok=False; c['답 '+r+'/'+want]+=1; break
        C.LOG.append((L.id(),y,u,int(r=='W'))); lo=lo[:]
        for q,l,h in box():
            if lo[q]<l: h2=hi[:]; h2[q]=l-1; st.append((lo[:],h2)); lo[q]=l
    nb[min(cnt,61)]+=1; done+=1; c['덮음' if ok else '못 덮음']+=1; ok or bad.append(i)
print(k,'상자',done,'/',len(B),'물음',nq,dict(c),'%.0fs'%(time.time()-T0),sorted(nb.items())[:12],'풀이기 상자',L.nb,flush=True)
open(f'ck/bad{k}','w').write('\n'.join(map(str,bad))+'\n'); C.LOG=list({q[0]:q for q in C.LOG}.values()); dumpq.save(L,C.LOG,f'ck/p{k}')
