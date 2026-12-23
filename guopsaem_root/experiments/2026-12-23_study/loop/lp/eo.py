"""둘-중-하나 도구(α: r→Z / β: r→x, γ: x→Z 강제)를 진짜 판에서 찾아 상수를 넓힌다. need벌 이상 서로 겹치지 않는 도구가 있으면 승으로 친다(새는 곳 검사는 아직 안 함 = 어림)."""
import sys,collections; sys.path[:0]=['cross','lp']; from rf import du
W=open('dict.txt').read().split(); Sy=sorted({w[-1] for w in W}|{'면'}); acc={w:[s for s in Sy if s==w[0] or du(s)==w[0]] for w in W}
def run(used,base,need,loops=True,verbose=0):
    al=[w for w in W if w not in used]; ex={s:[w for w in al if s in acc[w]] for s in Sy}; val=dict(base); why={}
    while True:
        ch=True
        while ch:
            ch=False
            for s in Sy:
                if s in val: continue
                if any(val.get(w[-1])=='L' for w in ex[s]): val[s]='W'; why[s]='패로 감'; ch=True
                elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'; why[s]='모두 승'; ch=True
        new=[]
        for r in Sy:
            if r in val: continue
            to=collections.defaultdict(list); [to[w[-1]].append(w) for w in ex[r]]; g=[]; usedw=set()
            if loops and len(to[r])%2==1: g.append(('고리',to[r][0]))
            for x in to:
                if x==r or x in val: continue
                T={w[-1] for w in ex[x] if val.get(w[-1])!='W'}
                if len(T)==1:
                    Z=next(iter(T))
                    if Z in (x,r): continue
                    c=[w for w in to.get(Z,[]) if w not in usedw]
                    if c: usedw.add(c[0]); usedw.add(to[x][0]); g.append((c[0],to[x][0],[w for w in ex[x] if w[-1]==Z][0]))
            if len(g)>=need: new.append((r,g))
        if not new: break
        # 도구가 가장 많은 것부터 하나씩 넣는다
        r,g=max(new,key=lambda a:len(a[1])); val[r]='W'; why[r]=g
    return val,why,ex
if __name__=='__main__':
    for nm,used,base in (('1단계',{'꾼둑','둑슨','슨몽'},{'꾼':'W','둑':'L'}),('2단계',{'꾼둑','꾼둑꾼둑','둑슨','슨몽','둑지꽝'},{'꾼':'L','둑':'L'}),('0단계',{w for w in W if w[-1]=='몽'},{})):
        for need in (2,1):
            v,why,ex=run(used,base,need); un=[s for s in Sy if s not in v]; eo=[s for s in why if isinstance(why[s],list)]
            print(nm,f'도구 {need}벌 이상:','승',sum(x=='W' for x in v.values()),'패',sum(x=='L' for x in v.values()),'미정',len(un),'| 도구로 정한 글자',len(eo),'| 면:',v.get('면','?'),'몽:',v.get('몽','?'),'꽝:',v.get('꽝','?'),'| 패',''.join(s for s in v if v[s]=='L')[:70])
            if need==2: print('   ',' ; '.join(s+':'+' , '.join('/'.join(t) for t in why[s][:2]) for s in eo[:9]))
