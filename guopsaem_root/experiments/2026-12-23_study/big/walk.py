# 증명서를 '전략'으로 읽는다: A의 첫 단어마다 B의 답. 상자는 필요한 것만 읽는다.
import collections,sys
P='big/shard/all17'; G=[l.split() for l in open(P+'.grp')]; S=open(P+'.syl').read().split(); off={}; by=collections.defaultdict(list)
f=open(P+'.cert','rb'); p=0
for l in f:
    if l[:1]!=b'R' and l.strip(): 
        a=l.split(None,3); off[int(a[0])]=p; by[int(a[1]),int(a[2])].append(int(a[0]))
    p+=len(l)
def box(i):
    f.seek(off[i]); l=f.readline().decode(); a,_,q=l.partition('|'); a=a.split()
    return int(a[1]),int(a[2]),{int(x):(int(lo),int(hi)) for x,lo,hi in (t.split(',') for t in a[4:])},[tuple(map(int,t.split(','))) for t in q.split()]
gi={w:g for g,ws in enumerate(G) for w in ws}; full=[len(ws) for ws in G]
def inb(c,fr): return all(lo<=fr[g] and (hi<0 or fr[g]<=hi) for g,(lo,hi) in c.items())
if __name__=='__main__':
    fr=full[:]
    for w in ('꾼둑','꾼둑꾼둑'): fr[gi[w]]-=1
    y=S.index('면'); R=[i for i in by[y,0] if inb(box(i)[2],fr)]; print('뿌리 상자',R[:5]); 
    for r in R[:1]:
        _,_,c,k=box(r); print('조건',len(c),'자식',len(k)); d=collections.defaultdict(list)
        for g,b in k: d[g].append(b)
        for g in d:
            for b in d[g][:1]:
                yy,rr,cc,kk=box(b); print(G[g],'→',S[yy],'WL'[1-rr],'조건',len(cc),'| B의 답',[G[a][0]+('(외 %d)'%(len(G[a])-1) if len(G[a])>1 else '') for a,_ in kk][:4])
    print('이미 쓰여 있어야 하는 조건:',[(G[g],lo,hi) for g,(lo,hi) in c.items() if hi>=0 and hi<full[g]]); print('남아 있어야 하는 단어 수:',sum(lo>0 for lo,hi in c.values()))
    exp={g for g,_ in k}; print('닫힘 규칙으로 지는 첫 단어:',[G[g] for g in range(len(G)) if G[g][0][0]=='면' and g not in exp])
