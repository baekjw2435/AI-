from chk import *
K='겅 긍 대칭 벚 사 억 첩 쟁 험 착 혜 객'.split(); r={}
for x in K+'란 후 벨 흉 절'.split(): v=val({nm(x)},5); r.setdefault(v[2][0][0],[]).append(x)
print('한 단어',r,flush=True); r={}; mx=0
for c in itertools.combinations(K,2):
    if set(c)<=set('겅 대칭 벚 사'.split()): continue
    v=val({nm(x) for x in c},6); r.setdefault(v[2][0][0],[]).append(''.join(c)); mx=max(mx,int(v[2][0].split()[2]))
print('두 단어',{k:(len(v),v if k!='L' else '') for k,v in r.items()},'가장 큰 자리 수',mx,flush=True)
