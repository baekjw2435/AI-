"""H0에서 'A 승'(=A가 몽 카드를 적어도 한 번 쓰게 만들 수 있다)을 틀림이 없는 방식(FULL=0)으로 다시 확인"""
import sys; sys.path[:0]=['lp']; from h0run import *
Q=H0(22,'0'); C={'꾼':'W','둑':'L'}; FW=[w for w in W if w[0]=='면']
for Y in sys.argv[2:]:
    u=[w for w in FW if w!='면'+Y]+['꾼둑','둑슨']; print(Y,'락을 A가 받음',Q.ask(u,C,[('락',0)],float(sys.argv[1]))[0],'| B가 받음',Q.ask(u+['몽생미셸','셸락'],C,[('락',1)],float(sys.argv[1]))[0],flush=True)
