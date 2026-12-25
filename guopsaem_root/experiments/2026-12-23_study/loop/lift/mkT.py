import sys; sys.path.insert(0,'/tmp/claude-0/s/277957607726/scratchpad/wf/a')
from lift import *
o=sys.argv[1]; G=[l.split() for l in open(M+'lp/n_2h.grp',encoding='utf8')]; ix=[int(x) for x in open(o+'.gidx')]; S=open(M+'lp/n_2h.syl',encoding='utf8').read().split()
g=[G[i] for i in ix]; T=[w for x in g for w in x]; open(o+'.grp','w').write('\n'.join(' '.join(x) for x in g)+'\n'); open(o+'.dict','w').write(' '.join(T)+'\n'); open(o+'.syl','w').write(' '.join(S)+'\n'); open(o+'.q','w').write('면 L\n')
print('판 T 단어',len(T),'묶음',len(g),'뺀 단어',2276-len(T))
r=audit('n_2h',revive=('또꼬냥꽝','또꼬망꽝'),show=False); print('뺀 단어 = U에서 두 단어를 되살린 것과 같은가',set(W)-set(T)==r['U'],'산 단어는 모두 T에',r['LW']<=set(T)); print('이름표로 설명 안 되는 뺀 단어',r['bad'])
ixs={s:i for i,s in enumerate(S)}
with open(o+'.g','w') as f:
    print(len(g),len(S),file=f)
    for x in g:
        src=[ixs[s] for s in S if s==x[0][0] or dueum(s)==x[0][0]]; print(len(x),ixs[x[0][-1]],len(src),*src,file=f)
open('empty.txt','w').close()
