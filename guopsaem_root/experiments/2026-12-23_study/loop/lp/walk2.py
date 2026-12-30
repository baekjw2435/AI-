"""walk2.py 이름 바탕 핵심자리번호 단어,단어,.. : 그 줄기를 따라간 자리의 답들과 값을 보인다"""
import sys,os; exec(open('lp/dup.py').read().split("for x in sorted(x for x in spl")[0].replace("sys.argv=sys.argv[:3]+['x','1']","AV=sys.argv[:]; sys.argv=sys.argv[:3]+['x','1']"))
x=int(AV[3]); y=x; g=int(R[x])
for wd in [t for t in AV[4].split(',') if t]:
    c=[z for z in K(y) if word(y,z)==wd or (z<n0 and e.g[path(z)[-1]][0]==wd)]
    if not c: print('없음',wd,[word(y,z) for z in K(y)]); sys.exit()
    y=c[0]; g=1-g
print(e.S[Y[y]],'이김을' if g else '짐을','보이기 값',[round(v,1) for v in pq(y)],'상태',st(y),'쓴 단어',len(path(y)))
for z in sorted(K(y),key=lambda z:(st(z)>=0,-pq(z)[1] if not g else pq(z)[0])):
    print('  ',word(y,z),{0:'짐',1:'이김',-1:'?'}[st(z)],[round(v,1) for v in pq(z)],'나눔',sub(z) if z in spl else 0)
