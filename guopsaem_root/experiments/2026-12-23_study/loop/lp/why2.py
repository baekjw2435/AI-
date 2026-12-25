import sys; sys.path.insert(0,'lp'); A=sys.argv[1:]; sys.argv=['x']
from mongp0 import *
P=A[0].split(','); U=P+['둑슨','슨몽']; lab={t[0]:t[1] for t in A[1].split(',') if t}
b,E=small('몽',U,lab); e=eng.Eng(U+sorted(E),'./lp/coreP12j',secs=5,tt=18,opts='SEMI 0'); print(e.ask2([],'몽'),e.nb)
def pv(y,used,d,ind):
    r=e.ask2(used,y)
    for w in out[y]:
        if w in used or w not in e.gi: 
            if w not in e.b and w not in used and e.val.get(w[-1]): print(' '*ind,w,'이름표',e.val[w[-1]])
            continue
        if w[-1]==y or 1:
            s=e.ask2(used+[w],w[-1]); 
            if (r=='W' and s=='L') or r=='L': print(' '*ind,y+r,w,s,e.nb,f'{e.sec:.1f}'); 
            if d and ((r=='W' and s=='L') or r=='L'): pv(w[-1],used+[w],d-1,ind+2)
            if r=='W' and s=='L': break
pv('몽',[],int(A[2]),0)
print('---- 팡'); K=['몽둥이춤','춤가락','락톤','톤팡질팡']
for ex,y in (([],'팡'),(['팡청현'],'현'),(['팡팡'],'팡'),(['팡팡','팡청현'],'현'),(['팡파짐'],'짐'),(['팡청'],'청')):
    try: r=e.ask2(K+ex,y); print(ex,y,r,e.nb,f'{e.sec:.1f}초',e.last.strip()[:200])
    except Exception as x: print(ex,y,repr(x)[:80])
print([w for w in SRC if w[-1]=='팡' and w in e.gi],'앙' in e.ix,'궤' in e.ix, e.val.get('앙'))
for x in '격향앙짐겅': print(x,e.val.get(x),[w for w in out[x] if w in e.gi or (w not in e.b)][:30])
