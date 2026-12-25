import sys,pickle,collections,statistics as st
n=sys.argv[1]; S,g,inv=pickle.load(open(f'lp/{n}.meta','rb')); cap=[len(x) for x in g]; blk=set()
stl=[l.split()[1:] for l in open(f'lp/{n}.st')]; w2g={w:i for i,ws in enumerate(g) for w in ws}; ALLB={w2g[x.split('/')[0]] for l in stl for x in l}
rem=[int(i) for l in open(f'lp/{n}.err') if l.startswith('## 남은 묶음') for i in l.split()[3:]]; REM={w2g[x.split('/')[0]] for i in rem for x in stl[i-1]}
print('살린 막을묶음',len(ALLB-REM)); B=[]; U=collections.Counter(); Lb=collections.Counter(); 
for l in open(f'lp/{n}.box'):
    a,_,b=l.partition(' |'); t=a.split(); y,r=int(t[1]),int(t[2]); u=[];lo=[]
    for c in t[4:]:
        q,x,z=map(int,c.split(','))
        if z!=-1 and q not in REM: u.append(q)
        if x>0: lo.append(q)
    B.append((y,r,tuple(sorted(u)),tuple(sorted(lo)),b.strip())); U.update(u); Lb.update(lo)
N=len(B); print('상자',N,'쓴 조건(남은 막힌 것 빼고)',st.mean(len(b[2]) for b in B),'남은 조건',st.mean(len(b[3]) for b in B))
nm=lambda i:'/'.join(g[i][:2])
print('쓴 조건 가운데 막을단어 몫',st.mean(sum(q in ALLB for q in b[2]) for b in B)); print('많은 쓴 조건:',' '.join(f"{nm(q)}{'*' if q in ALLB else ''}{c*100//N}%" for q,c in U.most_common(60)))
C=collections.Counter((b[0],b[1]) for b in B); print('글자별:',' '.join(f"{S[y]}{'W' if r else 'L'}{c}" for (y,r),c in C.most_common(40)))
# 막을 단어의 쓴 조건을 뺐을 때 겹치는 상자
f=lambda key: len({key(b) for b in B}); print('서로 다른 (글자,답,쓴,남은)',f(lambda b:b[:4]),'쓴 조건을 무시하면',f(lambda b:(b[0],b[1],b[3])),'막을 단어 쓴 조건만 무시하면',f(lambda b:(b[0],b[1],tuple(q for q in b[2] if q not in ALLB),b[3])),'남은 조건을 무시하면',f(lambda b:b[:3]),'글자·답만',len(C))
v=sorted(Lb.items(),key=lambda t:-min(t[1],N-t[1]))[:60]; print('갈리는 남은 조건:',' '.join(f"{nm(q)}{c*100//N}%" for q,c in v))
