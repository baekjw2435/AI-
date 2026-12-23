"""선택권 정리의 빈틈 점검. 정적 상수만 쓴다: (패) 모든 남은 출구가 승 글자, (승) 패 글자로 가는 남은 단어가 있음. 고리: 남은 답이 고리 하나뿐이면 승.
문맥 P: 1단계, 몽둥이춤·춤가락·낙타사슴·슴뻑(또는 슴뻑슴뻑)·뻑하면 쓰임. 1번 판: 뻑뻑 남음(뻑=승) / 2번 판: 뻑뻑 쓰임(뻑=패).
문맥 Z1: 춤꾼 길(꾼둑 둘 다 쓰임), Z2: 춤알못 길(꾼둑' 남음). 1번 판: 꽝꽝 남음(꽝=승) / 2번 판: 꽝=패."""
import sys; sys.path[:0]=['cross']; from rf import du
W=open('dict.txt').read().split(); Sy=sorted({w[-1] for w in W}|{'면'})
def clo(used,base):
    u=set(used); ex={s:[w for w in W if w not in u and (w[0]==s or w[0]==du(s))] for s in Sy}; val=dict(base); why={s:'가정' for s in base}
    ch=True
    while ch:
        ch=False
        for s in Sy:
            if s in val: continue
            g=[w for w in ex[s] if val.get(w[-1])=='L']; o=[w for w in ex[s] if val.get(w[-1])!='W']
            if g: val[s]='W'; why[s]='/'.join(g[:4]); ch=True
            elif not o: val[s]='L'; why[s]='출구가 모두 승: '+' '.join(f'{w}' for w in ex[s]); ch=True
            elif len(o)==1 and o[0][-1]==s and not any(du(x)==s for x in Sy if x!=s): val[s]='W'; why[s]='고리 '+o[0]; ch=True
    return val,why,ex
def rep(name,used,b1,b2,X):
    v1,y1,ex=clo(used[0],b1); v2,y2,ex2=clo(used[1],b2)
    print('=====',name); print('1번 판 승',''.join(s for s in Sy if v1.get(s)=='W'),'| 패',''.join(s for s in Sy if v1.get(s)=='L')); print('2번 판 승',''.join(s for s in Sy if v2.get(s)=='W'),'| 패',''.join(s for s in Sy if v2.get(s)=='L'))
    print('값이 다르게 정해진 글자:',[(s,v1.get(s,'?'),v2.get(s,'?')) for s in Sy if v1.get(s)!=v2.get(s)])
    # 나쁜 자리: 2번 판에서 A가 t에 서서 X로 들어가 이기는데 1번 판의 B가 t에서 이긴다는 보장이 없음
    bad=[t for t in Sy if any(w[-1]==X for w in ex2[t])]
    for t in bad:
        if v1.get(t)=='W': print(f'  {t}: 막힘 — 1번 판에서도 승({y1[t]})'); continue
        print(f'  {t}: 1번 판 값 {v1.get(t,"?")} | 1번 판 출구 {" ".join(w+":"+v1.get(w[-1],"?") for w in ex[t])}')
        for s in Sy:
            e=[w for w in ex[s] if w[-1]==t]
            if e: print(f'      위 {s} ({" ".join(e)}): 2번 판 {v2.get(s,"?")} {y2.get(s,"")[:60]} | 1번 판 {v1.get(s,"?")}')
P=['꾼둑','둑슨','슨몽','몽둥이춤','춤가락','낙타사슴','슴뻑','뻑하면']; rep('문맥 P',(P,P+['뻑뻑']),{'꾼':'W','둑':'L','뻑':'W'},{'꾼':'W','둑':'L','뻑':'L'},'뻑')
Z=['꾼둑','둑슨','슨몽','몽둥이춤','춤꾼','꾼둑꾼둑','둑지꽝','꽝쇄']; rep('문맥 Z1(바로 춤꾼)',(Z,Z+['꽝꽝']),{'꾼':'L','둑':'L','꽝':'W'},{'꾼':'L','둑':'L','꽝':'L'},'꽝')
Z=['꾼둑','둑슨','슨몽','몽둥이춤','춤알못','못둑','둑지꽝','꽝쇄']; rep('문맥 Z2(바로 춤알못)',(Z,Z+['꽝꽝']),{'꾼':'W','둑':'L','꽝':'W'},{'꾼':'W','둑':'L','꽝':'L'},'꽝')
