"""꽝에서의 선택권(보조정리 Z)을 막는 글자: 꿍 또 멩 푼 학 이 a0판(꽝꽝 남음, 꽝을 받으면 이김)에서 닫힘만으로 승인가"""
import sys; sys.path[:0]=['lp','cross']; from skel import *
base=['꾼둑','둑슨','슨몽','둑지꽝','꽝쇄','춤알못','못둑']
for S in ('벚','사포구름','역첩','회객',None):
    us=set(base)|{w for w in FW if S is None or w[1:]!=S}; v,ex=clo2(us,{'꽝':'W'}); print('남은 첫 단어',S,'| 꽝 말고:',' '.join(x+(v.get(x) or '?') for x in '꿍또멩푼학'),'면',v.get('면'))
    if S=='벚':
        for x in '꿍또멩푼학': print('   ',x,'출구',' '.join(w+('='+v[w[-1]] if w[-1] in v else '') for w in ex[x] if v.get(w[-1])!='W')[:230],'| 들어옴',len([w for w in W if w[-1]==x and w not in us]),[w for w in W if w[-1]==x][:8])
