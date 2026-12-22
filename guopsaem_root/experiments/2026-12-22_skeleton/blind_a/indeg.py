from base import *
inn=collections.defaultdict(list)
for w in W: inn[w[-1]].append(w)
syl=sorted(set(w[-1] for w in W)|{'면'})
print('low-outdegree nodes (<=2) with in-words')
for x in syl:
    if len(out(x))<=2: print(x,'out',out(x),'in',len(inn[x]),inn[x][:14])
print('low in-degree (<=2)')
for x in syl:
    if len(inn[x])<=2: print(x,'in',inn[x],'out',len(out(x)), 'LOOP' if any(w[-1]==x for w in out(x)) else '')
