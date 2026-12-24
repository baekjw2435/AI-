"""red10.py : 넓힌 한 번 문 규칙(R5)으로 여러 판이 얼마나 줄어드는지 견준다"""
import sys; sys.path.insert(0,'lp'); from loop1 import D,out,load; import loop5
SRC={w:set() for w in D}; [SRC[w].add(s) for s in out for w in out[s]]; END={w:w[-1] for w in D}
def red4(root,U=(),lab=None,HOLE=None,use=('R3','R4','R5')): return loop5.closure(root,D,SRC,END,U,lab,HOLE,use)
B7='멩꽝,푼체꽝,학산꽝,꿍꽝,꿍꽝꿍꽝,또꼬냥꽝,또꼬망꽝'.split(','); B8=B7+['춤가락']; INR=[w for w in open('lp/inr.txt').read().strip().split(',') if w]
if __name__=='__main__':
    T=['촉스톤','톤팡질팡']; P1='면대칭,칭칭,칭겅,겅겅,겅뚱,뚱깃,깃촉'.split(',')
    for nm,r,U,lab in [('8개 막음, 둑=W','면',B8,{'둑':'W'}),('0개 막음, 둑=W','면',[],{'둑':'W'}),('8개+락 단어 막음, 둑=W','면',B8+INR,{'둑':'W'}),('위 + 촉스톤·톤팡질팡 쓴 뒤 팡','팡',B8+INR+T+P1,{'둑':'W'}),('락 단어 산 채, 같은 자리 팡','팡',B8+T+P1,{'둑':'W'}),('8개, 낙 뿌리','낙',B8,{'둑':'W'}),('0개, 락 뿌리','락',[],{'둑':'W'}),('0개, 락 뿌리, 낙타사슴 뒤 슴','슴',['낙타사슴'],{'둑':'W'})]:
        a=red4(r,U,lab,None,('R3','R4')); b=red4(r,U,lab)
        k='톱틀름늠궤형팡톤촉킬락낙슴뻑끔듬짐겅죽'
        print(f"{nm}: 옛 {len(a['live'])}/{len(a['words'])} {a['ans'] or ''} → 새 {len(b['live'])}/{len(b['words'])} {b['ans'] or ''}"); print('   ',' '.join(f"{x}={b['lab'][x]}" if x in b['lab'] else f"{x}={'산' if x in b['live'] else '-'}" for x in k)); print('    새 규칙:',{s:v for s,v in b["why"].items() if "두 번" in str(v)})
