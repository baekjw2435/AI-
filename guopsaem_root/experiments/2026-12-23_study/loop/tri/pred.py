"""어림 검사: '전용 고리가 남은 글자는 받은 쪽 승'을 상수로 넣고 닫힘을 계산한 예측이 진짜 값과 얼마나 맞는가. 1단계 진짜 판의 무작위 자리."""
import sys,random,collections,time; sys.path[:0]=['.','cross']; from hub6 import *; from rf import du
random.seed(int(sys.argv[1])); T=float(sys.argv[2]); C=Climb('./core','LIVE 200000',tt=3); C.vb=0; W=open('dict.txt').read().split(); Sy=sorted({w[-1] for w in W}|{'면'}); acc={w:[s for s in Sy if s==w[0] or du(s)==w[0]] for w in W}
OUT={s:[w for w in W if s in acc[w]] for s in Sy}; IN={s:[w for w in W if w[-1]==s] for s in Sy}
def pred(u,y):
    """승/패/미정"""
    val={}; ex={s:[w for w in OUT[s] if w not in u] for s in Sy}; loop={s for s in Sy for w in ex[s] if w[-1]==s}
    q=1
    while q:
        q=0
        for s in Sy:
            if s in val: continue
            if any(val.get(w[-1])=='L' for w in ex[s]): val[s]='W'; q=1
            elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'; q=1
        if not q:
            for s in loop:
                if s not in val: val[s]='W'; q=1
    return val.get(y,'?'),val,loop
if __name__=='__main__':
    end=time.time()+T; st=collections.Counter(); ex=[]
    while time.time()<end:
        tgt=random.choice([10,40,80,120,160,200]); u=[]; us={'꾼둑','둑슨','슨몽'}|{w for w in W if w[-1] in '몽'}; y='면'
        while len(u)<tgt:
            o=[w for w in OUT[y] if w not in us and w[-1] not in '꾼둑꽝']
            if not o: break
            w=random.choice(o); u.append(w); us.add(w); y=w[-1]
        B=u+['꾼둑','둑슨','슨몽']; ub=set(B)
        for y in random.sample('객첩휼억쟁험칭궤덕형름척읍급벽탁균섭멸맹면현격춘견',8):
            if time.time()>end: break
            r=C.ask(B,y,0.15); p,val,loop=pred(ub,y); st[(y in loop),p,r]+=1
            if r!='?' and p!='?' and r!=p: ex.append((len(u),y,p,r,y in loop,' '.join(u)))
    print('고리 남음?, 예측, 진짜값:'); [print('  ',k,v) for k,v in sorted(st.items(),key=str)]
    for e in sorted(ex)[:4]: print('빗나감',str(e)[:260])
