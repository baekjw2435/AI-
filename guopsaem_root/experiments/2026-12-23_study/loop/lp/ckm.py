"""ckm.py 이름 글자.. : 중간 저장(.ck)의 상자 가운데 그 글자 자리의 값과 두는 수를 센다. 뿌리 증명 안에 있는 것만"""
import sys,struct,collections; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts='')
d=open(sys.argv[1],'rb').read(); m=struct.unpack_from('<i',d,0)[0]; root=struct.unpack_from('<2i',d,4)[1]; p=4+8*m; n=struct.unpack_from('<i',d,p)[0]; p+=4; B={}
for _ in range(n):
    x,y,r,k=struct.unpack_from('<4i',d,p); p+=16+4*k; q=struct.unpack_from('<i',d,p)[0]; p+=4; B[x]=(y,r,struct.unpack_from(f'<{2*q}i',d,p)); p+=8*q
s={root}; st=[root]
while st:
    for z in B[st.pop()][2][1::2]:
        if z in B and z not in s: s.add(z); st.append(z)
nm=lambda g:'/'.join(e.g[g]) if g>=0 else '?'
print('상자',n,'뿌리 증명',len(s))
for c in sys.argv[2:]:
    for r in (1,0):
        X=[x for x in s if e.S[B[x][0]]==c and B[x][1]==r]; C=collections.Counter()
        for x in X:
            K=B[x][2]
            if r==1: C[nm(K[0]) if K else '(규칙)']+=1
        print(c,'WL'[1-r],len(X),C.most_common(8) if r else '')
if 'P3' in __import__('os').environ:
    # 꽝꽝→꽝쇄→(쇄쇄)→쇄락 뒤의 락 상자에서 두는 수
    C=collections.Counter(); T=set(); par=collections.defaultdict(list)
    for x in s:
        K=B[x][2]
        for i in range(0,len(K),2):
            if K[i+1] in B: par[K[i+1]].append((x,nm(K[i])))
    for x in s:
        if e.S[B[x][0]]!='꽝' or B[x][1]!=0: continue
        for g,z in zip(B[x][2][::2],B[x][2][1::2]):
            if nm(g)!='꽝쇄' or z not in B: continue
            K=B[z][2]
            if not K: C['쇄 규칙']+=1; continue
            w=K[1]; C['쇄→'+nm(K[0])]+=1
            if w in B:
                for g2,z2 in zip(B[w][2][::2],B[w][2][1::2]):
                    if nm(g2).startswith('쇄락') and z2 in B: T.add(z2)
    print(C); D=collections.Counter(nm(B[z][2][0]) if B[z][2] else '(규칙)' for z in T); print('두 번째 락 상자',len(T),D.most_common(12))
    ex={}
    for z in sorted(T):
        mv=nm(B[z][2][0]) if B[z][2] else '(규칙)'
        if mv in ex or len(ex)>5: continue
        # 뿌리에서 오는 길 하나
        from collections import deque
        q=deque([(z,())]); seen={z}; P=None
        while q:
            v,pt=q.popleft()
            if v==root: P=pt; break
            for u,w in par[v]:
                if u not in seen: seen.add(u); q.append((u,(w,)+pt))
        ex[mv]=P; print(mv,'<=',' '.join(P) if P else None)
if 'HD' in __import__('os').environ:
    stt=[l.split(' ',1)[1].strip() for l in open('lp/gf1.st')]; rs=open('lp/gf1.ck.rest').read().split(); par=collections.defaultdict(list)
    for x in s:
        K=B[x][2]
        for i in range(0,len(K),2):
            if K[i+1] in B: par[K[i+1]].append(nm(K[i]))
    hd=collections.defaultdict(list)
    for i in rs: w=stt[int(i)-1].split('/')[0]; hd[w[0]].append(w)
    for h in sorted(hd,key=lambda h:sum(1 for x in s if e.S[B[x][0]]==h and B[x][1]==0)):
        X=[x for x in s if e.S[B[x][0]]==h and B[x][1]==0]; C=collections.Counter(w for x in X for w in set(par[x])); print(h,len(X),' '.join(hd[h]),'|',C.most_common(4))
if 'PR' in __import__('os').environ:
    # 이 글자를 상대에게 주는 우리 수: 부모 글자와 단어, 그 부모 자리의 다른 답이 상자로 있는지
    for c in __import__('os').environ['PR'].split(','):
        C=collections.Counter(); 
        for x in s:
            K=B[x][2]
            if B[x][1]==1:
                for g,z in zip(K[::2],K[1::2]):
                    if (z in B and e.S[B[z][0]]==c) or (g>=0 and e.g[g][0][-1]==c): C[nm(g)]+=1
        print('→'+c,sum(C.values()),C.most_common(12))
if 'KK' in __import__('os').environ:
    bl={l.split(' ',1)[1].strip() for l in open(f"lp/{__import__('os').environ['KK']}.st")}; C=collections.Counter()
    for x in s:
        if B[x][1]==1 and B[x][2] and nm(B[x][2][0]) in bl: C[nm(B[x][2][0])]+=1
    print('막은 단어 가운데 우리가 쓰는 것',C.most_common(20))
