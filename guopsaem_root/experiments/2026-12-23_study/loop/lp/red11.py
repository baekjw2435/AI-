"""red9.py : 모르는 자리(못둑 뒤의 둑)를 둔 채로도 안전한 '한 번 문' 규칙만 쓰는 줄이기.
s가 한 번 문이고, 못둑 뒤 세계 M(못둑·둑슨·슨몽과 들어온 단어 w0를 쓴 뒤 몽에서, M의 튼튼한 이름표로)에서도 s에 다시 못 들어오면 s=W. M의 이름표는 X(줄인 판의 산 단어)가 쓰였는지 몰라도 성립하는 것만."""
import sys; sys.path.insert(0,'lp'); from red8 import *
def safe(root,B,lab0=None,extra=(),HW=('못둑',),verbose=0,X=None):
    U=set(B)|set(extra); lab=dict(lab0 or {}); why={}; memo={}
    lab.setdefault('둑','W')
    X=X or red(root,U,{'둑':'W'},None,())['words']
    def ok(s,w0):
        # M에서 s에 다시 들어올 수 있나 (B만 막고 나머지는 모두 살아 있다고 본다)
        l,_,lv,L=robust('몽',set(B)|set(extra)|{'못둑','둑슨','슨몽',w0},X); return s not in lv or l.get(s) is not None and not any(w[-1]==s and w[0]!=s for w in L) , [w for w in L if w[-1]==s and w[0]!=s]
    while True:
        al=lambda s:[w for w in out[s] if w not in U and (lab.get(w[-1])!='W' or w in HW)]
        live={root}; st=[root]
        while st:
            for w in al(st.pop()):
                t=w[-1]
                if t not in live and t not in lab: live.add(t); st.append(t)
        ent=collections.defaultdict(set); [ent[w[-1]].add(w) for s in live for w in al(s) if w[-1]!=s]
        ch=False
        for s in sorted(live):
            if s==root: continue
            o=al(s); lo=[w for w in o if w[-1]==s]; ex=[w for w in o if w[-1]!=s]; own=all(set(SRC[w])&live=={s} for w in lo); g=[w for w in ex if lab.get(w[-1])=='L']; r=None
            if g: r=('W',g[0]+'→L')
            elif not ex and own: r=('LW'[len(lo)%2],f'겹말 {len(lo)}개뿐')
            elif own and len(lo)%2 and len(ent[s])==1:
                w0=next(iter(ent[s])); k=(s,w0)
                if k not in memo: memo[k]=ok(s,w0)
                if memo[k][0]: r=('W',f'한 번 문 {w0} {lo}')
            if r: lab[s]=r[0]; why[s]=r[1]; ch=True; break
        if not ch: break
    return lab,why,live,{w for s in live for w in al(s)},ent,memo
if __name__=='__main__':
    l,w,lv,L,ent,m=safe('면',B8:=['멩꽝','푼체꽝','학산꽝','꿍꽝','꿍꽝꿍꽝','또꼬냥꽝','또꼬망꽝','춤가락']); print('줄인 판',len(lv),'단어',len(L),'한 번 문',[k for k,v in w.items() if '한 번' in v]); print('못 쓴 것',{k:v[1] for k,v in m.items() if not v[0]})
    E=['톤팡질팡','팡청현','팡팡','궤팡']
    l,w,lv,L,ent,m=safe('현',B8,{},E,X=L); print('E',len(lv),len(L),''.join(sorted(lv)))
