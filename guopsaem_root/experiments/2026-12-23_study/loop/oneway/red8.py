"""red8.py : 둑으로 들어간 뒤의 세계(M)에서, 줄인 판의 산 단어 X가 쓰였는지 모른다고 두고도(어느 쪽이든) 성립하는 이름표를 퍼뜨린다. 몽이 W가 되면 '못둑 뒤의 둑=W'가 상수로 증명된다"""
import sys; sys.path.insert(0,'lp'); from red3 import *
from loop1 import out
import collections
def robust(root,U,X,lab=None):
    U=set(U); lab=dict(lab or {}); why={}; o0={s:[w for w in out[s] if w not in U] for s in out}
    while True:
        al=lambda s:[w for w in o0[s] if lab.get(w[-1])!='W']
        live={root}; st=[root]
        while st:
            for w in al(st.pop()):
                t=w[-1]
                if t not in live and t not in lab: live.add(t); st.append(t)
        ent=collections.defaultdict(set)
        for s in live:
            for w in al(s):
                if w[-1]!=s: ent[w[-1]].add(w)
        ch=False
        for s in sorted(live):
            if s in lab: continue
            o=al(s); lo=[w for w in o if w[-1]==s]; ex=[w for w in o if w[-1]!=s]; own=all(set(SRC[w])&live=={s} and w not in X for w in lo); g=[w for w in ex if lab.get(w[-1])=='L' and w not in X]; r=None
            if g: r=('W',g[0])
            elif not ex and own: r=('LW'[len(lo)%2],f'겹말 {len(lo)}개뿐')
            elif own and len(lo)%2 and len(ent[s])<=1 and s!=root: r=('W',f'한 번 문 {ent[s]} {lo}')
            if r: lab[s]=r[0]; why[s]=r[1]; ch=True; break
        if not ch: return lab,why,live,{w for s in live for w in al(s)}
        if root in lab: return lab,why,live,set()
if __name__=='__main__':
    B7='멩꽝,푼체꽝,학산꽝,꿍꽝,꿍꽝꿍꽝,또꼬냥꽝,또꼬망꽝'.split(','); B8=B7+['춤가락']
    b=red('면',B8,{'둑':'W'}); X=b['words']; print('X',len(X))
    for nm,U,XX in [('못둑 전',B8+['둑슨','슨몽'],X),('못둑 뒤',B8+['둑슨','슨몽','못둑'],X),('못둑 뒤, X 없이',B8+['둑슨','슨몽','못둑'],set())]:
        l,w,lv,L=robust('몽',U,XX); print(nm,'몽',l.get('몽'),w.get('몽'),'춤',l.get('춤'),w.get('춤'),'못',l.get('못'),w.get('못'),'산',len(lv),len(L),'L 글자',[k for k,v in l.items() if v=='L'])
    print([ (w,l.get(w[-1],'?')) for w in out['몽']]); print([(w,l.get(w[-1],'?')) for w in out['핀']],[(w,l.get(w[-1],'?')) for w in out['짐']][:20])
