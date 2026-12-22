"""does one return destroy another?  after B's own winning return of x (any A play), can B still win the blocked game after y?  walk all A plays of the first return with a fixed B choice."""
import sys; sys.argv=['x']
from sink import *
def good(y,U):
    L=play(y,U); d=[w for w in L if w[-1]=='면']; return d or [w for w in L if sink(w[-1],U|{w})=='L']
def show(h,y2):
    U=frozenset(h.split()); y=y2[-1]; g=good(y,U|{y2}); print(h,'|',y2,'뒤 B의 이기는 응수',g)
show('면사포구름 늠름 늠급 급사면','면벚'); show('면사포구름 늠름 늠쩍 쩍하면','면벚'); show('면대칭 칭칭 칭겅 겅겅 겅궤 궤도면','면겅'); show('면벚 벚꽃잎 잎덧거름 늠름 늠급 급사면','면사포구름')
for w in ('늠름','늠급','늠균','늠쩍'): 
    U=frozenset(['면사포구름','늠름',w]); y=w[-1]; print('면사포구름 늠름',w,'→ B',good(y,U)[:12])
U=frozenset('면벚 벚꽃잎'.split()); print('잎에서 A',[(a,good(a[-1],U|{a})[:6]) for a in play('잎',U)])
U=frozenset('면벚 벚꽃잎 늠름'.split()); print('늠름이 없을 때',[(a,good(a[-1],U|{a})[:6]) for a in play('잎',U)])
