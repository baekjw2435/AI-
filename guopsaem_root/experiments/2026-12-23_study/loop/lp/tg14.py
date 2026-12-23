"""지도의 자리들을 거점 막은 판에서. tg14.py 막을(락|락현|락름..) 물음초 총초"""
import sys,time; sys.path[:0]=['.','lp','cross']; from eng import *; from naive import NM
z,q,T=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); ban=[w for w in WW if w[-1] in z and w not in NM]; g='꾼둑 둑슨 슨몽'.split()
P={'B1 첩첩':'첩첩','B2 겅겅':'겅겅','B3 칭칭':'칭칭','B4 벚꽃잎':'벚꽃잎','B5 늠름':'늠름','B5b 잎':'늠름 늠쩍 쩍쩍 쩍하면 벚꽃잎','T1 긍휼형틀':'긍휼 휼형 형틀','T2 혜휼형틀':'혜휼 휼형 형틀','M1 억':'억지꾼','M2 쟁':'쟁기꾼','M3 접시험':'험담꾼','M4 회객':'객꾼','M5 착':'착즙 즙청 청꾼','M6 긍':'긍휼 휼방지쟁 쟁기꾼','M7 혜':'혜휼 휼방지쟁 쟁기꾼'}
ban=[w for w in ban if w!='셸락']; e=Eng(list(dict.fromkeys(NM+ban)),'./lp/coreP2',tt=12,opts='LIVE 400000;NOISE 3;SEED 1'); t0=time.time(); left=dict(P); t=q
while left and time.time()-t0<T:
    for k in list(left):
        if time.time()-t0>T: break
        s=left[k].split()+(g if k[0]=='M' else []); s=[w for w in s if w not in NM]; e.sett(min(t,max(.1,T-(time.time()-t0)))); y=s[-1][-1]; r=e.ask2(s,y)
        if r!='?': print(f'{k}: {y} 받는 쪽 {"승" if r=="W" else "패"} {time.time()-t0:.1f}초',flush=True); del left[k]
    t*=2
print('막음',z,'모름',' / '.join(left)); e.p.kill()
