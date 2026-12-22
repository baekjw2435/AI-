"""막힌 음절들 가운데 어느 음절을 막다른 곳으로 만들면(나가는 단어를 다 쓴 것으로 하면) 나머지가 풀리는가.
python3 findhub.py '쓴 단어' '추가로 뺄 단어' 준비초 후보당초"""
from hub2x import *
if __name__=='__main__':
    base=sys.argv[1].split(); rm=sys.argv[2].split(); pre=float(sys.argv[3]); per=float(sys.argv[4]); X=['면벚','면사포구름']; L=start(1,'1 5 1 1'); used=[w for w in FW if w not in X]+base+rm; S=[s for s in L.b.S if s!='면']; L.ask2(used,'면')
    R=[w for w in F if w[0] in '름늠' and w not in used]; climb(L,used+R,S,20,1,'름 막음')
    Z=climb(L,used,S,pre,0.2,'시작'); res=[]
    outs={h:[w for w in F if w[0] in (h,conv(h)) and w not in used] for h in S}; inn=collections.Counter(w[-1] for w in F)
    for h in sorted(Z+[s for s in '형락학벽삭회창급죽꾼읍청격덕' if s not in Z],key=lambda h:-inn[h]):
        z=climb(L,used+outs[h],Z,per,0.1,h,False); res.append((len(z),h,len(outs[h]),inn[h])); 
    print('막힌 음절',len(Z)); print(' '.join(f'{h}:{n}(나감{o}/들어옴{i})' for n,h,o,i in sorted(res)),flush=True)
