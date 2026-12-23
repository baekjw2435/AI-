"""선택권 정리들의 동시 귀납 점검. 문맥마다 상수 닫힘(귀납 가정: 모임 GS의 선택권 글자는 받은 쪽 승)을 만들고, 각 X에 대해 빈틈(나쁜 자리)이 Z까지 거슬러 올라오는지 본다."""
import sys; sys.path[:0]=['cross']; from rf import du
W=open('dict.txt').read().split(); Sy=sorted({w[-1] for w in W}|{'면'}); SRC={w:[s for s in Sy if s==w[0] or du(s)==w[0]] for w in W}
def clo(used,base,GS,extra={}):
    u=set(used); ex={s:[] for s in Sy}
    for w in W:
        if w not in u:
            for s in SRC[w]: ex[s].append(w)
    val=dict(base); why={s:'가정' for s in base}; gz={}; ch=True
    while ch:
        ch=False
        for s in Sy:
            if s in val: continue
            g=[w for w in ex[s] if val.get(w[-1])=='L']; o=[w for w in ex[s] if val.get(w[-1])!='W']; lo=[w for w in o if w[-1]==s]; ot=[w for w in o if w[-1]!=s]
            if g: val[s]='W'; why[s]='/'.join(g[:5]); ch=True
            elif not o: val[s]='L'; why[s]='모두 승으로: '+' '.join(ex[s]); ch=True
            elif len(lo)==1 and SRC[lo[0]]==[s] and (not ot or (s in GS and len({w[-1] for w in ot})==1 and all(SRC[w]==[s] for w in ot))): val[s]='W'; why[s]='선택권 '+lo[0]+(' / '+' '.join(ot) if ot else ''); ch=True; gz[s]=(lo[0],ot)
    return val,why,ex,gz
def leaks(K,base,GS,X,show=False):
    val,why,ex,gz=clo(K,base,GS)
    if X in base: # 꽝처럼 가정에 넣은 글자도 같은 식으로 다룬다
        val2={k:v for k,v in base.items() if k!=X}; val,why,ex,gz=clo(K,val2,GS)
    if X not in gz: return ('선택권 아님',val.get(X),why.get(X)),[]
    h,ot=gz[X]
    if not ot: return ('정확(다른 출구 없음)',),[]
    Z=ot[0][-1]; x=ot[0]; b={k:v for k,v in base.items() if k!=X}
    v1,y1,e1,_=clo(set(K)|{x},b,GS); v2,y2,e2,_=clo(set(K)|{x,h},b,GS)
    ent=[t for t in Sy if t!=X and any(w[-1]==X for w in e2[t])]
    Bm={t:None for t in ent if v1.get(t)!='W'}; Bp={}
    first=dict(Bm); ch=True
    while ch:
        ch=False
        for s in Sy:
            if s not in Bp and v2.get(s)!='W':
                for w in e1[s]:
                    if w[-1] in Bm and v1.get(w[-1])!='W': Bp[s]=w; ch=True; break
            if s not in Bm and v1.get(s)!='W':
                for w in e2[s]:
                    if w[-1] in Bp and v2.get(w[-1])!='W': Bm[s]=w; ch=True; break
    ok=Z not in Bp
    fl=[]
    for t in first:
        up=[s for s in Sy if v2.get(s)!='W' and any(w[-1]==t for w in e1[s])]
        if up: fl.append((t,v1.get(t,'?'),up[:12]))
    return ('정확' if ok else '빈틈',Z,len(ent)),fl
CT={'S1(문 한 번 뒤, 몽둥이춤·춤가락 사용)':(['꾼둑','둑슨','슨몽','몽둥이춤','춤가락'],{'꾼':'W','둑':'L'}),
 'S1b(문 한 번 뒤, 몽둥이춤만)':(['꾼둑','둑슨','슨몽','몽둥이춤'],{'꾼':'W','둑':'L'}),
 'Z1(꾼·둑 닫힘, 춤가락 사용)':(['꾼둑','꾼둑꾼둑','둑슨','슨몽','둑지꽝','몽둥이춤','춤가락'],{'꾼':'L','둑':'L'}),
 'Z1b(꾼·둑 닫힘)':(['꾼둑','꾼둑꾼둑','둑슨','슨몽','둑지꽝','몽둥이춤'],{'꾼':'L','둑':'L'}),
 'Z2(둑 닫힘, 꾼둑 하나 남음, 춤가락 사용)':(['꾼둑','둑슨','슨몽','둑지꽝','몽둥이춤','춤가락'],{'둑':'L','꾼':'W'}),
 'Z2b(둑 닫힘, 꾼둑 하나 남음)':(['꾼둑','둑슨','슨몽','둑지꽝','몽둥이춤'],{'둑':'L','꾼':'W'})}
if __name__=='__main__':
    for name,(K,b) in CT.items():
        # 후보: 문맥에서 선택권 모양인 모든 글자. 빈틈이 있는 것을 하나씩 빼며 가장 큰 자기모순 없는 모임을 찾는다
        GS=set(Sy)-{'쩍'}; rm=[]
        while True:
            val,why,ex,gz=clo(K,b,GS); cur=[X for X in gz if gz[X][1]]; r={X:leaks(K,b,GS,X) for X in cur}; badx=[X for X in cur if r[X][0][0]!='정확' and not r[X][0][0].startswith('정확')]
            if not badx: break
            # 들어오는 글자가 많은 것부터 뺀다
            X=max(badx,key=lambda X:(r[X][0][2] if len(r[X][0])>2 else 0)); rm.append((X,r[X][0],r[X][1][:4])); GS.discard(X)
        print('=====',name); print('살아남은 선택권:',' '.join(cur)); print('빠진 것:',' '.join(x[0] for x in rm)); 
        for x in rm:
            if x[0] in '뻑꽝벅딱': print('   ',x)
        print('승',len([s for s in val if val[s]=='W']),'패',''.join(s for s in val if val[s]=='L'))
