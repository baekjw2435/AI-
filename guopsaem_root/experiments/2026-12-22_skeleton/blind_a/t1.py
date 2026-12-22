from base import *
from globred import reduce
from tree import stat,OUT
S,L,Ws,log=reduce(W,'면')
# what if words into 슨 (other than 둑슨) are terminal wins, 슨몽 removed
for name,rem in [('no 둑슨 as win',{'둑슨','슨몽'}),('with 둑슨',{'슨몽'})]:
    S2,L2,W2,log2=reduce(W if 0 else [w for w in W if w not in rem],'면')
    print(name,len(S2),'L*',''.join(L2),'W*',''.join(W2))
    print([l for l in log2 if l[1]=='del' and 'loop' in l[2] and l not in log])
    print('first',[w for w in out('면') if w in S2])
# phase 2 static statuses
for U in [{'슨몽'},{'둑슨','슨몽'},{'둑슨','슨몽','꾼둑'}]:
    st=stat(frozenset(U)); 
    print(U,'L',''.join(x for x in st if st[x][0]=='L'),'W',''.join(x for x in st if st[x][0]=='W'))
    print('  몽 wins:',[w for w in out('몽') if w not in U and st.get(w[-1],'?')[0]=='L'])
