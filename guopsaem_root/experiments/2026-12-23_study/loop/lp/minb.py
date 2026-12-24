"""minb.py : 막은 단어와 씨앗 이름표를 주면 이름표가 붙지 않는 가장 작은 판(산 글자, 산 단어)을 구한다."""
import sys,collections; sys.path[:0]=['.','lp','cross']; from naive import W as WW,acc
IN=collections.defaultdict(list); EX=collections.defaultdict(list)
for w in WW:
    IN[w[-1]].append(w)
    for s in acc[w]: EX[s].append(w)
SY=sorted(set(EX)|set(IN))
def labels(A,blk,seed,loops=True):
    """A에서 낼 수 없는 단어만 열쇠로 써서 붙이는 이름표"""
    lam=dict(seed); why={s:('씨앗',) for s in seed}; ch=True
    while ch:
        ch=False
        for s in SY:
            if s in lam or s in A: continue
            al=[w for w in EX[s] if w not in blk]; k=[w for w in al if lam.get(w[-1])=='L' and not any(x in A for x in acc[w])]
            if k: lam[s]='W'; why[s]=('열쇠',k[0]); ch=True; continue
            rest=[w for w in al if lam.get(w[-1])!='W']
            if not rest: lam[s]='L'; why[s]=('다짐',); ch=True; continue
            if loops and all(w[-1]==s and list(acc[w])==[s] for w in rest): lam[s]='W' if len(rest)&1 else 'L'; why[s]=('고리',len(rest)); ch=True
    return lam,why
def minboard(root,blk,seed={},hole=()):
    A={root}
    while True:
        lam,why=labels(A|set(hole),blk,seed); new=set()
        for s in A:
            for w in EX[s]:
                if w in blk: continue
                z=w[-1]
                if z in A or z in hole or lam.get(z)=='W': continue
                new.add(z)
        if not new: break
        A|=new
    lv=[w for w in WW if w not in blk and any(s in A for s in acc[w]) and (w[-1] in A or w[-1] in hole)]
    return A,lam,why,lv
if __name__=='__main__':
    K8='멩꽝,푼체꽝,학산꽝,꿍꽝,꿍꽝꿍꽝,또꼬냥꽝,또꼬망꽝'.split(','); C=['춤가락']; P=['팡청현']
    for nm,b,seed,h in [('9개 막음, 씨앗 없음',K8+C+P,{},()),('9개 막음, 둑=W',K8+C+P,{'둑':'W'},()),('8개 막음(팡청현 산다), 둑=W',K8+C,{'둑':'W'},()),('~꽝만 막음, 씨앗 없음',K8,{},()),('~꽝만 막음, 둑=W',K8,{'둑':'W'},()),('안 막음, 씨앗 없음',[],{},()),('안 막음, 둑=W',[],{'둑':'W'},()),('안 막음, 둑=W 꽝=W',[],{'둑':'W','꽝':'W'},()),('안 막음, 둑=W 꽝=W 쇄=W',[],{'둑':'W','꽝':'W','쇄':'W'},())]:
        A,lam,why,lv=minboard('면',set(b),seed,h); print(nm,'| 산 글자',len(A),'산 단어',len(lv),'| 이름표 W',sum(v=='W' for v in lam.values()),'L',sum(v=='L' for v in lam.values()))
        if '안 막음' in nm: print('   꽝',lam.get('꽝','산' if '꽝' in A else '?'),'둑',lam.get('둑','산' if '둑' in A else '?'),'쇄',lam.get('쇄','산' if '쇄' in A else '?'),'락',lam.get('락','산' if '락' in A else '?'))
