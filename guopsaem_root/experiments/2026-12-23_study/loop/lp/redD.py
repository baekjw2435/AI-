import sys; sys.path.insert(0,'lp'); from red3 import *
B7='멩꽝,푼체꽝,학산꽝,꿍꽝,꿍꽝꿍꽝,또꼬냥꽝,또꼬망꽝'.split(','); S=['둑슨','슨몽','몽둥이춤','춤가락']
I=open('lp/inrd.txt').read().strip().split(',')
def sh(nm,r,U,lab=None):
    a=red(r,U,lab,None,()); b=red(r,U,lab,None); print(f"{nm:34s} 옛 {len(a['live'])}/{len(a['words'])} 새 {len(b['live'])}/{len(b['words'])} 답 {b['ans']}",' '.join(s+b['lab'].get(s,'산' if s in b['live'] else '-') for s in '둑꽝락톤팡면탁객급창쌈못춤꾼촉킬낙')); return b
sh('락 (꽝=W)','락',S,{'꽝':'W'}); b=sh('락, 락 단어 막음','락',S+I,{'꽝':'W'}); print({k:v for k,v in b['why'].items() if '한 번' in v})
c=sh('락, 락=W','락',S,{'꽝':'W','락':'W'}); sh('쇄(꽝=W, 락=W)','쇄',['둑슨','슨몽','몽둥이춤','춤알못','못둑','둑지꽝','꽝쇄'],{'꽝':'W','락':'W'}); sh('쇄(꽝=L, 락=W)','쇄',['둑슨','슨몽','몽둥이춤','춤알못','못둑','둑지꽝','꽝꽝','꽝쇄'],{'꽝':'L','락':'W'})
em=open('lp/em.blk').read().strip().split(','); L=c['words']; print('em 단어 중 새 규칙으로 죽은 것',[w for w in em if w not in L]); print('아직 산 것',[w for w in em if w in L])
