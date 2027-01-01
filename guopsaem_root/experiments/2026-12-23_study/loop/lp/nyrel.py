"""nyrel.py : 풀린 잎(바라던 답)의 '뉘 뒤의 길'과 같은 길을 가진 다른 잎이 얼마나 있고, 이미 물었을 때 어땠나"""
import json,collections,re,sys; sys.path[:0]=['.','lp','cross']
import pickle
G=[l.split()[0] for l in open('lp/'+sys.argv[1])] if len(sys.argv)>1 else None
LF=[json.loads(l) for l in open('lp/gr2.one')]; st={}
for l in open('lp/nyleaf.log',errors='replace'):
    m=re.match(r'(\S+) (\d+) (\S) (\d) (\d+) (?:(\S+) )?([WL?]) ',l)
    if m: st.setdefault(m.group(2),[]).append(m.group(7))
print('물은 잎',len(st),collections.Counter(v[-1] for v in st.values())); rel=collections.defaultdict(list)
for d in LF:
    for c,p,k,*_ in d[5]:
        if d[4][:len(p)]==p: rel[tuple(d[4][len(p):]),d[3]].append((str(d[0]),c,k))
import os
win=[('4022553',1595200),('4228953',1653576)]; wr=set()
for r,v in rel.items():
    for x,c,k in v:
        if (x,c) in win: wr.add(r); print('풀린 길',x,c,k,r)
json.dump([[list(r[0]),r[1]] for r in wr],open('lp/gr2.relw','w'))
for r in wr:
    v=rel[r]; print(r,'같은 길의 잎',len(v),'물은 결과',collections.Counter((st.get(x) or ['안물음'])[-1] for x,_,_ in v))
print('첫 말마다 [바란 답,반대,못 품]'); cl=collections.defaultdict(lambda:[0,0,0]); K={str(d[0]):d for d in LF}
for x,v in st.items():
    d=K.get(x)
    if d: k=d[5][0][2]; w='W' if d[3] else 'L'; cl[k][0 if v[-1]==w else 2 if v[-1]=='?' else 1]+=1
print(dict(cl)); print('가까움이 적힌 것',sum(1 for _ in open('lp/nyleaf.pn')) if os.path.exists('lp/nyleaf.pn') else 0)
