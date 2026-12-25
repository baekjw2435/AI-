import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'lp'); from red10 import *
def show(b,title):
    print('==',title,'ans',b['ans'],'live',len(b['live']),'words',len(b['words']))
for r in ['둑','락','팡','꽝','몽']:
    b=red4(r,[],{}); show(b,'root '+r+' no hyp')
b=red4('면',[],{'둑':'W'}); show(b,'면, 둑=W'); L=b['lab'];
for x in '팡꽝락몽현궤앙뜰뜩낙둑슨뻑슴쇄풍막':
    print(x, L.get(x), 'live' if x in b['live'] else '-', 'out:', ' '.join(f"{w}{'*' if w in b['words'] else ''}({L.get(w[-1],'?')})" for w in out.get(x,[])))
    print('    in:', ' '.join(f"{w}{'*' if w in b['words'] else ''}" for w in D if w[-1]==x))
print(b.keys())
