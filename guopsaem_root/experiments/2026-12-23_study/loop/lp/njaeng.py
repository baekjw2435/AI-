"""jaeng.py 이름 바탕 _ : 뉘 길목마다 거슬러 올라가며 우리 차례 자리에 어떤 답들이 있고 지금 값이 무엇인지 센다"""
import sys,subprocess as sp; P0_=sp.Popen; exec(open('lp/liv.py').read().split("eng.subprocess.Popen=lambda")[0]); sp.Popen=P0_
W1=collections.defaultdict(list)
for g in range(N):
    if cap[g]>0:
        for s_ in src[g]: W1[s_].append(g)
for c in '쟁볕뉘춤':
    print(c,[(nm(g),cap[g]) for g in W1[ix[c]]][:40])
C=[int(l.split()[0]) for l in open(f'lp/{A}.crits')]; C=[x for x in C if S[Y[x]]=='뉘']
print(len(C),[k for k in globals() if k in ('ptr','kn','kg','K','par','pa','V','R','L','path','n0','need','NEED','ch','kids','Q')])
k=collections.Counter(); d=collections.Counter()
for x in C:
    p=[nm(int(g)) for g in path(x)]; k[' '.join(p[-4:])]+=1; d[len(p)]+=1
print(k.most_common(12)); print(sorted(d.items()))
