import sys,glob; from rf import *
W=open('../dict.txt').read().split(); R=glob.glob('/tmp/claude-0/s/277957607726/scratchpad/astra/z1/04/04-4*')[0]
H='면쟁 쟁기꾼 꾼둑 둑슨 슨몽 몽꾼 꾼둑꾼둑 둑지꽝 꽝쇄 쇄수룩 눅십 십칠첩 첩섭 섭육십 십삼현 현몽'.split()
L={f:set(open(f'{R}/{f}.txt').read().split()) for f in ('L15','L403','L404','LH1','LH2')}
def cmp(n,A,B): print(n,'나',len(A),'아스트라',len(B),'| 나만',sorted(A-B),'| 아스트라만',sorted(B-A))
A,v,S=reduce([w for w in W if w not in H[:15]],'현'); cmp('15수 뒤 현',A,L['L15'])
nm=[w for w in W if w not in H and not(w[-1]=='몽' and w!='몽중설몽')]  # 정리 B: 몽 진입 제외
for extra,f in ((['몽고주름'],'L404'),(['몽둥이맛','맛기름'],'L404'),(['몽고주름','늠름'],'L403')):
    A,v,S=reduce([w for w in nm if w not in extra],'름'); cmp(' '.join(extra)+' 뒤 름 '+str(v),A,L[f])
