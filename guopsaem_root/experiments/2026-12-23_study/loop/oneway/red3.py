import sys,os; sys.path.insert(0,'lp'); from loop1 import D,out,load; from loop3 import closure
SRC={w:set() for w in D}; [SRC[w].add(s) for s in out for w in out[s]]; END={w:w[-1] for w in D}
def red(root,U=(),lab=None,HOLE=None,use=('R3','R4')): return closure(root,D,SRC,END,U,lab,HOLE,use)
if __name__=='__main__':
    B7='멩꽝,푼체꽝,학산꽝,꿍꽝,꿍꽝꿍꽝,또꼬냥꽝,또꼬망꽝'.split(','); u=set(open('lp/unh.txt').read().replace('\n',',').split(',')) if os.path.exists('lp/unh.txt') else set()
    for nm,r,U,lab,H in [('온전한 판(막은 것 0)','면',[],{},None),('온전, 둑=W','면',[],{'둑':'W'},None),('온전, 둑=W 꽝=W','면',[],{'둑':'W','꽝':'W'},None),('온전, 둑=W 꽝=L','면',[],{'둑':'W','꽝':'L'},None),
      ('꽝7+춤가락 막음, 둑=W','면',B7+['춤가락'],{'둑':'W'},None),('춤가락만 막음, 둑=W','면',['춤가락'],{'둑':'W'},None),('꽝7 막음, 둑=W','면',B7,{'둑':'W'},None),('9개 막음, 씨앗 없이','면',B7+['춤가락','팡청현'],{},None),('8개 막음, 씨앗 없이','면',B7+['춤가락'],{},None)]:
        a=red(r,U,lab,H,()); b=red(r,U,lab,H); print(f"{nm:22s} 옛 {len(a['live'])}/{len(a['words'])}  새 {len(b['live'])}/{len(b['words'])} 답 {b['ans']} 이름표 {len(b['lab'])} 한 번 문 {sum('한 번' in v for v in b['why'].values())} 꽝{b['lab'].get('꽝','산' if '꽝' in b['live'] else '-')} 락{b['lab'].get('락','산' if '락' in b['live'] else '-')} 톤{b['lab'].get('톤','산' if '톤' in b['live'] else '-')} 팡{b['lab'].get('팡','산' if '팡' in b['live'] else '-')}")
