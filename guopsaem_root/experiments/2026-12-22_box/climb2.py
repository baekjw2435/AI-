"""길목 음절 h의 단어를 0개 → 1개 → 2개… 남긴 판을 차례로 푼다.
python3 climb2.py '쓴 단어' '뺄 단어' h 단계당초 [K]"""
from hub2x import *
if __name__=='__main__':
    base=sys.argv[1].split(); rm=sys.argv[2].split(); h=sys.argv[3]; lim=float(sys.argv[4]); K=int(sys.argv[5]) if len(sys.argv)>5 else 9; X=['면벚','면사포구름']; L=start(1,'1 5 1 1'); used=[w for w in FW if w not in X]+base+rm; S=[s for s in L.b.S if s!='면']; L.ask2(used,'면')
    R=[w for w in F if w[0] in '름늠' and w not in used]; climb(L,used+R,S,20,1,'름 막음',False)
    O=[w for w in F if w[0] in (h,conv(h)) and w not in used]
    for k in range(0,min(K,len(O))+1):
        for Y in itertools.combinations(O,k): climb(L,used+[w for w in O if w not in Y],S,lim,1,h+' '+(' '.join(Y) or '막음'))
