"""되돌리기: A가 받은 면을 'B의 목표'로 놓았을 때, 상대 수를 다 막으며 면으로 되돌아올 수 있는 글자를 끝까지 구한다(단어 수는 따지지 않음)."""
import collections,sys
W=open('dict.txt').read().split()
def du(c):
    o=ord(c)-0xAC00; t=o%28; m=o//28%21; l=o//588; nl=l
    if l==5: nl=11 if m in(2,6,7,12,17,20) else 2 if m in (0,1,8,11,13,18) else l
    elif l==2 and m in (6,12,17,20): nl=11
    return chr(0xAC00+nl*588+m*28+t)
S={w[-1] for w in W}|{'면'}; out={s:[w for w in W if w[0] in (s,du(s))] for s in S}
def fix(goal,dead=()):
    """A에게 주면 되는 글자 GA, B가 받으면 되는 글자 GB (단계 수와 함께)"""
    GA={s:0 for s in goal}; GB={}; why={}
    for s in S:
        if not [w for w in out[s] if w not in dead]: GA[s]=0
    ch=True; k=0
    while ch:
        ch=False; k+=1
        for s in S:
            if s not in GB:
                c=[w for w in out[s] if w not in dead and w[-1] in GA and GA[w[-1]]<k]
                if c: GB[s]=k; why[s]=c; ch=True
        for s in S:
            if s not in GA:
                o=[w for w in out[s] if w not in dead]
                if all(w[-1] in GB and GB[w[-1]]<=k for w in o): GA[s]=k; ch=True
    return GA,GB,why
FW=[w for w in W if w[0]=='면']
for nm,dead in (('진짜 판',()),('문 쓰인 판(둑슨 슨몽 꾼둑)',('둑슨','슨몽','꾼둑')),('꾼둑 둘 다 쓰임',('꾼둑','꾼둑꾼둑'))):
    GA,GB,why=fix({'면'},dead); print('==',nm,'A에게 주면 되는 글자',len(GA),sorted(GA,key=GA.get)); print('   B가 되돌리는 글자',len(GB))
    for w in FW: print('  ',w,GB.get(w[-1]),'|',why.get(w[-1],[])[:6])
    ng=[s for s in S if s not in GB]; print('   못 되돌리는 글자',len(ng))
