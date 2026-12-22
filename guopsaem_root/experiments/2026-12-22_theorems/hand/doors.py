from core import *
F=load('full'); lab,C,log=core(F,'면')
for x in log:
    if 'ONE DOOR' in x: print(x[0],'all words ending here in the full list:',[w for w in F if w[-1]==x[0] and w[0]!=x[0]],'loops',[w for w in F if w[0]==w[-1]==x[0]])
