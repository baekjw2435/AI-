"""홀짝 갈림 확인: 상태 S(B가 균을 받음). 균핵균 뒤 A의 수, 탁객 뒤 A의 수."""
from pi import *
def ev(L,X,D,y,t): L.sett(t); return L.ask2(U(X,D),y)
def opts(y,D): 
    seen={}; 
    for w in F:
        if w[0] in (y,conv(y)) and w not in D and w[0]!='면': seen.setdefault((w[0],w[-1]),w)
    return list(seen.values())
S0={'긍2':'억지꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균','긍1':'억지꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱그스름 늠름 늠균','억':'쟁기꾼 억샛잎 잎덧거름 늠름 늠균','쟁':'억지꾼 쟁봉틀 틀기름 늠름 늠균','쟁b':'억지꾼 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균','혜':'억지꾼 혜휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균'}
if __name__=='__main__':
    X='객'; L=start(1,'1 5 1 1',tt=8); t=float(sys.argv[1])
    for k in sys.argv[2:]:
        D=G+S0[k].split(); print('##',k,'v(면)=',ev(L,X,D,'면',2),flush=True)
        D1=D+['균핵균']; print('  균핵균 뒤 A의 수:',' '.join(w+'→'+ev(L,X,D1+[w],w[-1],t) for w in opts('균',D1)))
        D2=D1+['균탁','탁객']; print('  균핵균 균탁 탁객 뒤 A의 수:',' '.join(w+'→'+ev(L,X,D2+[w],w[-1],t) for w in opts('객',D2)))
        D3=D+['균탁']; print('  균탁 뒤 A의 수:',' '.join(w+'→'+ev(L,X,D3+[w],w[-1],t) for w in opts('탁',D3)),flush=True)
        Q=D+['균탁','탁객','객객']; print('  Q1 객:',ev(L,X,Q,'객',5),' Q2 객:',ev(L,X,Q+['균핵균'],'객',5),flush=True)
