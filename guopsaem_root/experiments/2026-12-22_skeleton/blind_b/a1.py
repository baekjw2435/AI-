from g import *
print(len(W),len(set(W)),'firsts',len(B),'lasts',len(End))
print('면',len(moves('면')),moves('면'))
print('ending 면',len(End['면']),End['면'])
S=set(End)|{'면'}
print('received syllables',len(S),'dead',[ (s,len(End[s])) for s in S if not moves(s)])
# removal of words by naive: syllables with small deg
print(sorted([(len(moves(s)),len(End[s]),s) for s in S])[:80])
