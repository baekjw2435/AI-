import sys,lzma,subprocess; sys.path.insert(0,'/tmp/claude-0/s/277957607726/scratchpad/wf/a')
from lift import *
rev=['또꼬냥꽝','또꼬망꽝','돔얌꿍','꿍꿍','꿍꽝','꿍꽝꿍꽝']; g=[l.split() for l in open('T0.grp')]; n=len(g); g+=[['돔얌꿍'],['꿍꿍'],['꿍꽝','꿍꽝꿍꽝']]
open('T2.grp','w').write('\n'.join(' '.join(x) for x in g)+'\n'); T=[w for x in g for w in x]; open('T2.dict','w').write(' '.join(T)+'\n'); S=open('T0.syl').read().split(); open('T2.syl','w').write(' '.join(S)+'\n'); open('T2.q','w').write('면 L\n')
r=audit('n_2h',revive=rev,show=False); print('판 T2 단어',len(T),'뺀 단어가 U-6개와 같은가',set(W)-set(T)==r['U'],'산 글자',len(r['live']),'산 단어',len(r['LW']),'설명 안 되는 단어',r['bad'])
ix={s:i for i,s in enumerate(S)}
with open('T2.g','w') as f:
    print(len(g),len(S),file=f)
    for x in g: src=[ix[s] for s in S if s==x[0][0] or dueum(s)==x[0][0]]; print(len(x),ix[x[0][-1]],len(src),*src,file=f)
p=subprocess.Popen('xz -1 > T2.cert.xz',shell=True,stdin=subprocess.PIPE,text=True)
for l in lzma.open('T0.cert.xz','rt'):
    a,b=l.split('|',1); h=a.split(' ',4); p.stdin.write(f'{h[0]} {h[1]} {h[2]} {int(h[3])+1} {h[4].rstrip()} {n+1},1,1 |{b}')
p.stdin.close(); p.wait()
