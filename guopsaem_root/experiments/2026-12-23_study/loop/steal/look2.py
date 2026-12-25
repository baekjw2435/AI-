import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'lp'); from red10 import *
def show(b,title):
    print('==',title,'ans',b['ans'],'live',len(b['live']),'words',len(b['words']))
    if b['ans']: print('   why root')
b=red4('면',[],{'둑':'W'}); show(b,'면'); 
for x in '팡꽝몽앙뜰뜩궤톤꾼학쇄춤': print(x,b['lab'].get(x),b['why'].get(x), 'live' if x in b['live'] else '')
print('춤 out',out.get('춤'),'톤 out',out.get('톤'))
print('in 춤',[w for w in D if w[-1]=='춤'])
for r,U in [('몽',['둑슨','슨몽']),('락',['둑슨','슨몽','몽둥이춤','춤가락']),('락',['둑슨','슨몽','몽글락']),('꽝',['둑슨','슨몽'])]:
  for h in [{}, {'둑':'L'},{'둑':'L','꽝':'W'},{'둑':'W'}]:
    c=red4(r,U,dict(h)); show(c,(r,U,h)); 
    for x in '몽꽝팡궤앙뜰뜩톤락낙현홍객격멸밑접청춘쾌향흉꿍또멩푼학쇄': print(f"{x}={c['lab'].get(x,'-')}{'*' if x in c['live'] else ''}",end=' ')
    print()
