"""어려운 길 위의 자리에서 예측(판별0, 판별1, 한 수 앞보기)이 틀리는 비율과 틀린 자리. errs.py 씨앗 총초 첫단어"""
import sys; w0=sys.argv[3]; T0=float(sys.argv[2]); sys.argv=[sys.argv[0],sys.argv[1],'0','.05',w0]
exec(open('lp/knuth.py').read().split("while time.time()-t0<T:")[0]); e1=EV(U0,'1'); t0=time.time(); P={}
def note(us,y):
    q=ask(us,y)
    if q!='?': P[(y,frozenset(us))]=(q,list(us))
while time.time()-t0<T0*.7:
    us=[w0]; y=w0[-1]
    while time.time()-t0<T0*.7:
        r=reps(us,y); q=[(w,ask(us+[w],w[-1])) for w in r]; [note(us+[w],w[-1]) for w in r]; h=[w for w,a in q if a=='?']
        if any(a=='L' for _,a in q) or not h: break
        w=R.choice(h); us=us+[w]; y=w[-1]; v=e(us); g=[x for x in reps(us,y) if x[-1]==y or v[x[-1]]=='L']; g=g or reps(us,y); R.shuffle(g); q=[(x,ask(us+[x],x[-1])) for x in g[:8]]; [note(us+[x],x[-1]) for x in g[:8]]; h=[x for x,a in q if a=='?']
        if not h: break
        x=R.choice(h); us=us+[x]; y=x[-1]
n=collections.Counter(); bad=[]; tr=collections.Counter()
for (y,k),(q,us) in P.items():
    a=e(us)[y]; triv=(y,q)
    n['전체']+=1; n['예측0 틀림']+=a!=q; 
    if time.time()-t0<T0: b=e1(us)[y]; l=e.look(us,y,1); n['비교']+=1; n['예측1 틀림']+=b!=q; n['예측0(같은 표본) 틀림']+=a!=q; n['한 수 앞보기 틀림']+=l!=q
    if a!=q: bad.append((len(us),y+q,us)); tr[y+q]+=1
print(w0,dict(n)); print('틀린 글자',tr.most_common(20)); json.dump(bad,open(f'lp/errs_{sd}.json','w'),ensure_ascii=False)
