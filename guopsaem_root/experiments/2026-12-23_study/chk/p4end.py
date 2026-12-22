"""P4 on the full restricted board {벚,사}: P4end after the line = same as board with 늠쩍 쩍쩍 쩍하면 used (closed set {면,름,쩍}, hand lemma)."""
import sys; A=sys.argv[:]; sys.argv=['kk4.py','P4','','',A[1]]
import kk4; from kk4 import *; from dumpq import save
u=P['P4'][0]; C='급수꾼 꾼둑 둑슨 슨몽 몽고주름 늠균'.split(); base=REM+u+C
J={'end':(base+['늠쩍','쩍쩍','쩍하면'],'균'),'a':(base+['늠쩍','쩍쩍','쩍하면','면사포구름'],'균'),'b':(base+['늠쩍','쩍하면','면사포구름'],'균')}
for k in A[2].split(','):
    U,tgt=J[k]; say('=====',k,tgt); r,_=stage(U,tgt,set(),pre=8,need=True); say(k,'→',r)
    if r!='?':
        solved(U,tgt,r); kk4.KEEP[(tgt,frozenset(U))]=L.id(); save(L,LOG,'p4_'+A[2].replace(',','')); say('saved')
