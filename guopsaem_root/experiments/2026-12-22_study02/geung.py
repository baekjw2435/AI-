import sys, os, subprocess; sys.path.insert(0,'../../me'); a=sys.argv[1:]; sys.argv=['x']
W=[w for w in open('reduced2.txt').read().split() if w not in ('면긍','긍긍') and (a[0]=='with' or w!='형애긍')]
from dead2 import reduce
hist=a[1].split(',') if a[1]!='-' else []; W=[w for w in W if w not in hist]; s=hist[-1][-1] if hist else '긍'
v,W2,st=reduce(W,s)
from cmp import *
if v=='?':
    m=ModelV3('\n'.join(W2).encode(),len(W2)); x,c,_=m.position({'initial_syllable':s,'history':[]}); c,stt=m.normalize(x,c)
    o='받은 사람 '+'패승'[stt] if stt!=-1 else subprocess.run(['../../me/t8',a[2],'12000000','16','80'],input=text(m,x,c),capture_output=True,text=True).stdout.strip()[:75]
else: o='줄이기만으로 판정: 받은 사람 '+v
print('형애긍','있음' if a[0]=='with' else '없음','| 수순',a[1],'| 받은 음절',s,'| 단어',len(W2),'|',o)
