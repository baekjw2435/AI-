"""tr.py mode : k2b.cert (꾼둑 x2 used) -> same boxes on the board where only 셸락 (or only 슨몽) is used. Regime constants: 꾼 L, 둑 W, 슨 L, 몽 W."""
import sys; from stair import *
mode=sys.argv[1]; b=B(F,'면'); g=lambda w: b.gi[w]; kk=str(g('꾼둑'))
add={'셸락':[(g('셸락'),0,0),(g('몽생미셸'),1,-1),(g('둑슨'),1,-1)],'슨몽':[(g('슨몽'),0,0),(g('둑슨'),1,-1),(g('몽꾼'),1,-1)]}[mode]; sk={str(x[0]) for x in add}
C={str(b.ix[y]) for y in '꾼둑슨몽셸'}; n=drop=0; o=open(sys.argv[2]+'.cert','w'); bad=0
for l in open('../me/big/k2b.cert'):
    a,k=l.rstrip('\n').split('|'); a=a.split()
    if a[1] in C: drop+=1; continue
    cs=[]
    for x in a[4:]:
        gg,lo,hi=x.split(',')
        if gg==kk: bad+=(lo,hi)!=('0','0'); continue
        if gg in sk: bad+= hi!='-1'; continue
        cs.append(x)
    cs+=[f'{x},{y},{z}' for x,y,z in add]; o.write(' '.join(a[:3]+[str(len(cs))]+cs)+' |'+k+'\n'); n+=1
o.close()
for e in ('grp','syl'): open(sys.argv[2]+'.'+e,'w').write(open('../me/big/k2b.'+e).read())
open(sys.argv[2]+'.q','w').write(''.join(l.replace(' 꾼둑 꾼둑꾼둑','').rstrip()+' '+mode+'\n' for l in open('../me/big/k2b.q') if l.strip()))
print('boxes',n,'dropped (cluster)',drop,'unexpected conditions',bad)
