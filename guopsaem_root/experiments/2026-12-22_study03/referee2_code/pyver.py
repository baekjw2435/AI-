# separate raw-rule verifier of a dumped strategy (one case per dump)
import sys,collections
D='/home/user/AI-/.work/research/guopsaem_root/theory/2026-12-22/루트단어_2276.txt'
keep=set(sys.argv[2].split(','))
W=[w for w in open(D,encoding='utf8').read().split() if w[0]!='면' or w in keep]
assert sum(w[0]=='면' for w in W)==len(keep)
A=dict(zip('라래로뢰루르','나내노뇌누느')); B=dict(zip('랴려례료류리냐녀녜뇨뉴니','야여예요유이야여예요유이'))
def conv(c):
    k=ord(c)-0xAC00
    if not 0<=k<11172: return c
    t=k%28; o=chr(ord(c)-t); r=A.get(o) or B.get(o)
    return chr(ord(r)+t) if r else c
by=collections.defaultdict(list)
for w in W: by[w[0]].append(w)
def words(s): return by[s]+(by[conv(s)] if conv(s)!=s else [])
S=collections.defaultdict(dict); first=None
for l in open(sys.argv[1],encoding='utf8'):
    k,a,b,n=l.split(); first=first or k; S[k][a]=(b,n)
seen={}; st=[(first,'면',frozenset())]; ends=0; checked=0
while st:
    k,s,u=st.pop()
    if k in seen:
        assert seen[k]==(s,u); continue
    seen[k]=(s,u)
    leg=[w for w in words(s) if w not in u]
    if not leg: ends+=1; continue
    for a in leg:
        b,n=S[k][a]; assert b not in u and b!=a and b in words(a[-1]); checked+=1
        st.append((n,b[-1],u|{a,b}))
print(sys.argv[2],'OK states',len(seen),'replies',checked,'ends',ends)
