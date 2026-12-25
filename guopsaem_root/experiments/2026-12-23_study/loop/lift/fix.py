import sys; sys.path.insert(0,'/tmp/claude-0/s/277957607726/scratchpad/wf/a')
from lift import *
rev=set(); k=0
r=audit('n_2h',show=False)
print('이름표'); 
for s in sorted(r['lab'],key=lambda x:r['rank'][x]): print(s,r['lab'][s],r['rank'][s],r['why'][s],end=' | ')
print()
print('산 글자',' '.join(sorted(r['live'])))
print('이름표도 없고 산 글자도 아닌 글자',[s for s in LET if s not in r['lab'] and s not in r['live']])
while r['bad']:
    print('라운드',k,'설명 안 됨',len(r['bad']),r['bad']); k+=1
    rev|=set(r['bad']); old=r; r=audit('n_2h',revive=rev,show=False); print('  되살린 뒤 산 글자',len(old['live']),'→',len(r['live']),'새 글자',sorted(r['live']-old['live']),'산 단어',len(old['LW']),'→',len(r['LW']),'새 산 단어',sorted(r['LW']-old['LW']),'사라진 이름표',[(s,old['lab'][s]) for s in old['lab'] if s not in r['lab']])
print('끝. 되살릴 단어 모두',len(rev),sorted(rev),'새로 산 단어',sorted(r['LW']-audit('n_2h',show=False)['LW']))
for s in '둑뚝못꿍꽝쇄춤락멩푼돔또학':
    print(s,'산' if s in r['live'] else r['lab'].get(s),'out:',[(w,'산' if w[-1] in r['live'] else r['lab'].get(w[-1])) for w in OUT.get(s,[])][:60])
