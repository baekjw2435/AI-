import json,glob,math,collections
R=[json.loads(l) for f in glob.glob('t5_*.js') for l in open(f)]; ok=[r for r in R if r[3]!='모름']; g=lambda v:math.exp(sum(map(math.log,v))/len(v))
print('견준 판',len(ok),'| 정확 / 우리 단어만',round(g([r[3]/r[7] for r in ok]),2),'| 우리 단어만 / 상대 단어까지 잊기',round(g([r[7]/r[9] for r in ok]),2),'| 꺼낸 상대 단어 가운데값',sorted(r[12] for r in ok)[len(ok)//2],'최대',max(r[12] for r in ok)); big=[r for r in ok if r[3]>=5000]; print('큰 판만',len(big),round(g([r[3]/r[7] for r in big]),2),round(g([r[7]/r[9] for r in big]),2)); print('못 찾음',sum(r[8]!='우리승' for r in ok))
P=collections.defaultdict(dict); [P[r[0],r[1]].update({r[2]:r}) for r in ok]; a=[];b=[]
for d in P.values():
    for n in d:
        if n+30 in d and d[n+30][2]>=390: a.append(d[n+30][3]/d[n][3]); b.append(d[n+30][9]/d[n][9])
print('30묶음 더할 때 배수: 정확',round(g(a),2),'잊기',round(g(b),2),'표본',len(a))
