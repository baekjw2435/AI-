"""nyside.py : 길목마다 아직 남은 잎(하나만 바라던 답이면 길목이 풀리는 것)의 수와 가까움 비를 모아, 바라던 쪽과 반대쪽 중 어느 쪽이 가까운지 본다"""
import json,collections
LF=[json.loads(l) for l in open('lp/gr2.one')]; Sy=json.load(open('lp/nylite.json'))['Sy']; PN={l.split()[0]:l.split() for l in open('lp/nyleaf.pn')}; no=set(open('lp/nyleaf.no').read().split()); cr={l.split()[0]:l.split() for l in open('lp/gr2.crits')}; ok=set(open('lp/n2.ok').read().split())
O=collections.defaultdict(list)
for d in LF:
    x=str(d[0]); k=PN.get(x); r=None if not k else (int(k[2])+1)/(int(k[1])+1)
    for q in d[5]:
        if str(q[0]) in cr and str(q[0]) not in ok: O[q[0]].append(('반대' if x in no else r,Sy[d[1]],d[3],x))
R=[]
for c,v in O.items():
    a=[q[0] for q in v if isinstance(q[0],float)]; R.append((max(a) if a else -1,c,cr[str(c)][1],sum(q[0]=='반대' for q in v),sum(q[0] is None for q in v),len(a),len(v)))
R.sort(); B=[-2,0,.1,.3,1,3,8,1e9]; N=['안 물음','0.1아래','0.1~0.3','0.3~1','1~3','3~8','8이상']
for nm,f in (('뉘',lambda c:c=='뉘'),('다른',lambda c:c!='뉘')):
    h=collections.Counter(); m=collections.defaultdict(list)
    for r in R:
        if f(r[2]): i=max(j for j in range(7) if r[0]>=B[j]); h[i]+=1; m[i].append(r)
    print(nm,'길목',sum(h.values())); 
    for i in range(7):
        if h[i]: z=m[i]; med=lambda k: sorted(r[k] for r in z)[len(z)//2]; print('  가장 좋은 비',N[i],h[i],'곳, 가운데값: 반대로 나온 잎',med(3),'안 물은 잎',med(4),'물은 잎',med(5),'모두',med(6))
print('잎 목록에 없는 길목',len(set(cr)-ok-{str(c) for c in O}))
W=collections.Counter(); T=collections.Counter(); D={str(d[0]):d for d in LF}; G=[]
for c,v in O.items():
    a=[q for q in v if isinstance(q[0],float)]
    if cr[str(c)][1]!='뉘' or not a: continue
    b=max(a); 
    if b[0]>=3: q=[q for q in D[b[3]][5] if q[0]==c][0]; W[q[3],b[1]+str(b[2])]+=1; T[int(float(PN[b[3]][3]))]+=1; G.append((b[0],c,b[3],q[3]))
print('비 3 이상 뉘 길목의 가장 좋은 잎:',W.most_common(14)); print('그 잎의 마지막 한도',T.most_common())
json.dump(sorted(G,reverse=True),open('lp/nyside.js','w'))
