import re,sys,collections
L=[l.strip() for l in open(sys.argv[1],encoding='utf-8-sig') if l.strip()]; rows={}; 
for l in L:
    m=re.match(r'(.)\s*:\s*(.*)$',l); assert m,l; rows[m[1]]=[w.strip() for w in m[2].split(',') if w.strip()]
W=sorted({w for v in rows.values() for w in v}); print('줄',len(rows),'단어',len(W)); old=open('/home/user/AI-/.work/research/basic_root/words_817.txt').read().split(); O=set(old); S=set(W)
print('새로 들어온',sorted(S-O)); print('빠진 수',len(O-S)); gone=sorted(O-S); g=collections.Counter()
pairs=[(a,b) for a in gone for b in gone if a<b and a[0]==b[-1] and a[-1]==b[0]]; print('빠진 것 중 서로 짝',len(pairs),pairs[:12]); print('빠진 단어',gone)
ends={w[-1] for w in W}; print('줄이 없는 끝 글자',sorted(ends-set(rows))); open(sys.argv[2],'w').write('\n'.join(W)+'\n')
