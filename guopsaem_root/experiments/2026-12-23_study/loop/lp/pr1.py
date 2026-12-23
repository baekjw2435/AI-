import sys; sys.path[:0]=['.','lp','cross']; import naive as N
base=N.NM+N.G; v0,*_=N.pred(base,{}); f=lambda v:''.join(sorted(s for s in v if v[s]=='L'))
def show(nm,u):
    v,b,why,ex=N.pred(base+u,{}); d=[s+str(v0.get(s))[0]+'→'+str(v.get(s))[0] for s in N.Sy if v.get(s)!=v0.get(s)]; y=u[-1][-1]
    print(nm,'| 받는',y,'예측',v.get(y),'| 이기는 답',[w for w in ex[y] if v.get(w[-1])=='L'],'| 바뀐 글자',' '.join(d)); return v,ex
P='늠름 늠균 균핵균 균락 락톤 톤팡질팡 팡팡 팡청현'.split()
show('늠름',['늠름']); show('균핵균',P[:3]); v,ex=show('락에서',P[:4]); show('현 자리',P)
v,b,why,ex=N.pred(base+P,{})
for y in '락톤현창획격척칭읍윤벽급': print(y,v.get(y),why.get(y,''),'지는 글자로 가는 답',[w for w in ex[y] if v.get(w[-1])=='L'][:8],'고리',[w for w in ex[y] if w[-1]==y])
print('락으로 가는 단어 수',len([w for w in N.W if w[-1]=='락']),'톤으로',[w for w in N.W if w[-1]=='톤'],'락에서',[w for w in N.W if '락' in N.acc[w]])
