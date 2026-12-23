"""넬을 받은 쪽이 늘 이기는가: 몽꾼은 쓰였고 슨몽은 안 쓰인 국면(손 증명의 빈틈)을 무작위로 만들어 풀어 본다."""
import sys,random; from hub6 import *
W=open('dict.txt').read().split()
def du(c):
    o=ord(c)-0xAC00; t=o%28; m=o//28%21; l=o//588; nl=l
    if l==5: nl=11 if m in(2,6,7,12,17,20) else 2 if m in (0,1,8,11,13,18) else l
    elif l==2 and m in (6,12,17,20): nl=11
    return chr(0xAC00+nl*588+m*28+t)
out=lambda c:[w for w in W if w[0] in (c,du(c))]
if sys.argv[1]=='l':
    for c in '넬슨몽꾼둑': print(c,out(c),'| 들어옴',len([w for w in W if w[-1]==c]),[w for w in W if w[-1]==c][:14])
    sys.exit()
rng=random.Random(int(sys.argv[1])); C=Climb('./core','LIVE 60000',tt=6); C.vb=0; g=C.L.b.gi; ys=[w for w in W if w in g]
c=collections.Counter(); T=time.time(); ex=[]
FIX={'몽꾼','슨몽','둑슨','꾼둑','꾼둑꾼둑','넬슨'}
while time.time()-T<float(sys.argv[2]):
    p=rng.choice([0,.02,.05,.1,.2,.3,.5,.7]); u=['몽꾼',rng.choice(['꾼둑','꾼둑꾼둑'])]+[w for w in ys if w not in FIX and rng.random()<p]
    r=C.ask(u,'넬',.8); c[p,r]+=1
    if r=='L' and len(ex)<3: ex.append((p,len(u)))
print(sorted(c.items())); print('넬 L 예',ex)
