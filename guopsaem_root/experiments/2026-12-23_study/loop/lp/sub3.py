"""sub3.py cert grp syl "단어 단어 .." 깊이 : 증명서에서 그 길을 따라간 뒤의 S 전략과 부분 크기"""
import sys
f,gr,sy,P,D=sys.argv[1:6]; D=int(D); G=[l.split() for l in open(gr)]; S=open(sy).read().split(); B={}; last=None
for l in open(f):
    a,_,b=l.partition('|'); t=a.split(); i=int(t[0]); B[i]=(S[int(t[1])],int(t[2]),[tuple(map(int,x.split(','))) for x in b.split()])
k={z for b in B.values() for _,z in b[2]}; r=[i for i,b in B.items() if b[0]=='면' and b[1]==0 and i not in k][0]
nm=lambda g:'/'.join(G[g][:2])
def size(i):
    s={i}; st=[i]
    while st:
        for _,z in B[st.pop()][2]:
            if z not in s: s.add(z); st.append(z)
    return len(s)
i=r
for w in P.split():
    n=[z for g,z in B[i][2] if w in G[g]]
    if not n: print(w,'없음. 여기서 있는 수:',[nm(g) for g,_ in B[i][2]],B[i][0],B[i][1]); sys.exit()
    i=n[0]; print(w,'상자',size(i))
def go(i,d):
    y,v,K=B[i]
    if d>=D: return
    if v==1:
        if not K: print('  '*d+f'({y} 규칙으로 이김)'); return
        g,z=K[0]; print('  '*d+'S:',nm(g),size(z)); go(z,d)
    else:
        if not K: print('  '*d+'  규칙으로 끝'); return
        for g,z in K: print('  '*d+'  F:',nm(g),size(z)); go(z,d+1)
go(i,0)
