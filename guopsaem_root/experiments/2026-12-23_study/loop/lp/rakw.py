"""rakw.py 이름 바탕 : 볕뉘 뒤 뉘 뿌리의 나무에서 락 자리(우리가 받음/상대가 받음)가 어떤 답으로 풀렸는지, 안 풀린 것은 어디에 힘을 썼는지 센다"""
import sys,os,collections; import numpy as np; sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
wd=lambda z: e.g[int(D[z-n0])][0] if z>=n0 else '(바탕)'+e.S[Y[z]]
F=[x for x in spl if x<n0 and e.S[Y[x]]=='뉘' and R[x]==1]; print('뉘 뿌리',len(F),'푼 것',sum(V[x]>=0 for x in F)); st=collections.defaultdict(list); sol=collections.Counter(); ws=collections.defaultdict(lambda:[0,0,0,0,[]])
def chain(x,tag,dep=0):      # 뉘 → (뉘뉘) → 뉘우춤 → 춤가락 → 락
    for z in K(x):
        w=wd(z) if z>=n0 else ('뉘뉘' if e.S[Y[z]]=='뉘' else '(바탕)'+e.S[Y[z]])
        if w=='뉘뉘' and dep==0: yield from chain(z,'뉘뉘 뒤(상대가 락)',1)
        elif w=='뉘우춤':
            yield tag+' 춤',z
            if z in spl:
                for q in K(z):
                    if wd(q)=='춤가락': yield tag+' 락',q
for x in F:
    for tag,z in chain(x,'바로(우리가 락)'): st[tag].append((x,z))
for tag,q in st.items():
    print(tag,len(q),'푼 것',collections.Counter('이김' if V[z]==1 else '짐' for x,z in q if V[z]>=0),'안 푼 것',sum(V[z]<0 for x,z in q),'그중 나눈 것',sum(V[z]<0 and z in spl for x,z in q))
for x,z in st['바로(우리가 락) 락']:
    if z not in spl: continue
    for t in K(z):
        a=ws[wd(t)]; a[0]+=1; a[1]+=V[t]==0; a[2]+=V[t]==1
        if V[t]<0: a[3]+=1; a[4].append((two(t)[0],sub(t)))
print('우리가 받은 락에서의 답: 단어, 자리 수, 이김으로 풀린 수, 실패로 풀린 수, 남은 수, 남은 것의 값(중앙)·나눔 합')
for w,a in sorted(ws.items(),key=lambda t:-t[1][0])[:40]:
    c=np.array(a[4],float) if a[4] else np.zeros((1,2)); print('  ',w,a[0],a[1],a[2],a[3],np.median(c[:,0]).round(1),int(c[:,1].sum()))
ws=collections.defaultdict(lambda:[0,0,0,0,[]]); left=[]; tot=[]
for x,z in st['뉘뉘 뒤(상대가 락) 락']:
    if z not in spl: continue
    n_=0
    for t in K(z):
        a=ws[wd(t)]; a[0]+=1; a[1]+=V[t]==0; a[2]+=V[t]==1
        if V[t]<0: a[3]+=1; a[4].append((two(t)[1],sub(t))); n_+=1
    left.append(n_); tot.append((two(z)[0],two(z)[1]))
print('상대가 받은 락: 자리',len(left),'아직 막아야 할 답 수',np.percentile(left,[0,10,50,90]),'짐을 보이는 값',np.percentile(np.array(tot)[:,0],[1,10,50,90]).round(1),'이김을 보이는 값',np.percentile(np.array(tot)[:,1],[10,50,90]).round(1))
print('단어, 자리 수, 상대 이김으로 풀린 수(막지 못함), 막은 수, 남은 수, 막는 값(10·50·90%)·나눔 합')
for w,a in sorted(ws.items(),key=lambda t:-t[1][3])[:40]:
    c=np.array(a[4],float) if a[4] else np.zeros((1,2)); print('  ',w,a[0],a[1],a[2],a[3],np.percentile(c[:,0],[10,50,90]).round(1),int(c[:,1].sum()))
