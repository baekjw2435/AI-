"""stat.py 바탕 살릴단어 "쓴 단어들" : 닫힘(+고리 규칙)으로 정해지는 글자를 살리기 앞뒤로 비교한다"""
import sys,collections; sys.path[:0]=['.','lp','cross']
from naive import acc
bn,w0,ph=sys.argv[1:4]; st=[l.split()[1:] for l in open(f'lp/{bn}.st')]; rest=[int(x) for x in open(f'lp/{bn}.ck.rest').read().split()]
W0=set(); blk=[]
for i in rest:
    for grp in st[i-1]:
        ws=grp.split('/')
        (W0.update(ws) if w0 and w0 in ws else blk.extend(ws))
used0='꾼둑,둑슨,슨몽,몽생미셸,셸락'.split(',')+ph.split()
def marks(dead):
    al=[w for w in acc if w not in dead]; out=collections.defaultdict(list); inn=collections.defaultdict(list)
    for w in al:
        for s in acc[w]: out[s].append(w)
        inn[w[-1]].append(w)
    M={}; L=set(out)|set(inn); how={}
    while True:
        ch=True
        while ch:
            ch=False
            for y in L:
                if y in M: continue
                if any(M.get(w[-1])==0 for w in out[y]): M[y]=1; ch=True
                elif all(M.get(w[-1])==1 for w in out[y]): M[y]=0; ch=True
        new=[]
        for z in L:
            if z in M: continue
            lo=[w for w in out[z] if w[-1]==z]; 
            if not lo or len(lo)%2==0: continue
            if any(len(acc[w])>1 and any(s!=z and s not in M for s in acc[w]) for w in lo): continue
            d=[w for w in inn[z] if w[-1]==z and w not in lo and any(s not in M for s in acc[w])]
            if not d: new.append(z); how[z]=('고리',lo)
            elif len(d)==1 and len(lo)==1: new.append(z); how[z]=('문하나',lo,d)
        if not new: return M,out,how
        M[new[0]]=1
u=set(used0); a,oa,ha=marks(u|set(blk)|W0); b,ob,hb=marks(u|set(blk))
print('정해진 글자',len(a),len(b),'남은 글자',len([y for y in oa if y not in a]),len([y for y in ob if y not in b])); 
print('막았을 때 안 정해진',' '.join(y for y in oa if y not in a and oa[y])[:200]); print('살렸을 때 안 정해진',' '.join(y for y in ob if y not in b and ob[y])[:300]); print('막음 규칙',ha); print('살림 규칙',hb)
