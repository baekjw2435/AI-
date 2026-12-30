"""live.py 이름 바탕 : 남은 바탕 자리를 위에서부터 보여 준다(깊이, 글자, 승패, 값, 나눈 수, 바탕 수, 가장 싼 다른 수)"""
import sys,os; sys.argv=sys.argv[:3]+['x','1']; exec(open('lp/tview.py').read().split("if __name__")[0])
b=[x for x in range(n0) if L[x] and V[x]<0]; cb=set(b); lead={}
from collections import deque
dep={int(o.root):0}; dq=deque([int(o.root)])
while dq:
    x=dq.popleft()
    for z in K(x):
        if z in cb and z not in dep: dep[z]=dep[x]+1; dq.append(z)
print('남은',len(b),'이김',sum(R[x]==1 for x in b),'짐',sum(R[x]==0 for x in b))
for x in sorted(b,key=lambda x:(dep.get(x,99),x)):
    q=[z for z in K(x) if V[z]<0]; kb=[z for z in q if z<n0]; al=sorted((T.get(z) or two(z),z) for z in q if z>=n0)
    print(dep.get(x,'?'),e.S[Y[x]],'LW'[R[x]],x,'나눔',sub(x) if x in spl else '-','남은 바탕 답',[f"{e.S[Y[z]]}{z}" for z in kb][:6],'다른 수',' '.join(f'{word(x,z)}({t[0]:.0f},{sub(z) if z in spl else 0})' for t,z in al[:5]) if R[x] else '다른 답 '+' '.join(f'{word(x,z)}({t[1]:.0f})' for t,z in al[:5]))
