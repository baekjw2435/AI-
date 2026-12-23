"""첫 단어가 하나도 안 남았다고 놓았을 때(면을 돌려주면 이김) 면x 뒤의 자리. 풀이기 하나로 차례대로."""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *; from gend import FW as F0
A=F0+['억']; e=Eng(['면'+x for x in A],'./core',tt=12,opts='LIVE 300000;NOISE 3;SEED 1'); print('정해진 글자',len(e.val),'면',e.val.get('면'),'남은 글자',len(e.S)); 
for x in A:
    y=x[-1]; e.sett(3); r=e.ask2(['면'+a for a in A],y); print(x,'받는 쪽',r,'%.2f초 노드 %d 상자 %d'%(e.sec,e.nodes,e.nb),'닫힘 답 '+str(e.sup.get(y)) if y in e.val else '')
print('닫힘으로 정해진 패',''.join(y for y,v in e.val.items() if v=='L')); print('닫힘으로 정해진 승',' '.join(f'{y}:{e.sup[y]}' for y,v in e.val.items() if v=='W'))
