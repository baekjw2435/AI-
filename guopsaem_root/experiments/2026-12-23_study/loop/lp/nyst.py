"""nyst.py 이름 바탕 _ : 뉘 길목에서 뉘뉘 가 있고 없고의 차이를 만드는 말들(멸뉘·앙뉘와 거기로 가는 말)이 남아 있는지, 관련 글자의 말 목록"""
import sys,subprocess as sp; P0_=sp.Popen; exec(open('lp/liv.py').read().split("eng.subprocess.Popen=lambda")[0]); sp.Popen=P0_
outw=lambda c:[(nm(g),cap[g]-pre.count(g)) for g in range(N) if ix[c] in src[g] and cap[g]-pre.count(g)>0]; inw=lambda c:[(nm(g),cap[g]-pre.count(g)) for g in range(N) if to[g]==ix[c] and cap[g]-pre.count(g)>0]
for c in '뉘멸앙격삽균춤쟁볕락': print(c,'나가는',outw(c)); print('   들어오는',inw(c))
C=[l.split() for l in open(f'lp/{A}.crits')]; C=[int(c[0]) for c in C if c[1]=='뉘']; k=collections.Counter(); tot=collections.Counter(); W_=['격멸','멸균','멸뉘','앙뉘','격앙','삽앙','쟁쟁','뉘뉘','균핵균','형성면','뻑하면','뻑뻑','쟁첩','쟁형','첩첩','형형','팡팡','급급','락막락','낙낙','벽이지벽']
W_=[w for w in W_ if w in G]
for x in C:
    u=collections.Counter(pre+[int(g) for g in path(x)]); f=tuple(w for w in W_ if cap[G[w]]-u[G[w]]>0); k[f]+=1
    for w in f: tot[w]+=1
print(len(C)); print('남아 있는 곳 수',dict(tot)); print(len(k),[(b,[w for w in W_ if w not in a]) for a,b in k.most_common(12)])
