import re,json,glob
S=open('/home/user/AI-/.work/research/basic_root/SOLVED_KO.md').read(); a,b=S.split('## 받는 쪽이 지는 음절')
def tab(t): return {c for l in t.splitlines() for m in [re.match(r'\| ([가-힣()]+) \| (.+?) \| .*? \| ([\d,]+) \|',l)] if m for c in re.findall('[가-힣]',m[1])}
K={c:'W' for c in tab(a)}; K.update({c:'L' for c in tab(b.split('## 추정표와')[0])}); K['적']='W'
tot={}
for f in ('p0.json','p1.json'):
    o=json.load(open(f)); bad=[(c,v[0],K[c]) for c,v in o.items() if c in K and v[0]!=K[c]]; print(f,'답',len(o),'정답지에 있는 것',sum(c in K for c in o),'틀림',bad,'정답지에 없는 음절',[(c,v[0]) for c,v in o.items() if c not in K])
    for c,v in o.items(): assert tot.setdefault(c,v[0])==v[0],c
print('두 계산 합쳐',len(tot),'서로 어긋남 0')
