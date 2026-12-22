"""Everything the letter states, checked again from the rules alone (this file shares no code with the solver or the tree builder)."""
import hashlib; from functools import lru_cache
raw=open('dict.txt','rb').read(); print('sha',hashlib.sha256(raw).hexdigest()=='07722e5c24a50fabaaf9dbb688ef239f7f87d4d40d9e99e4b542e0c81cd32cd6'); F=raw.decode().split(); assert len(F)==len(set(F))==2280
A,Bv='ㄹㄴㅇ','' 
def conv(s):
    n=ord(s)-44032; a,b,c=n//588,n%588//28,n%28; V='ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'[b]
    if a==5 and V in 'ㅑㅕㅖㅛㅠㅣ' or a==2 and V in 'ㅕㅛㅠㅣ': a=11
    elif a==5 and V in 'ㅏㅐㅗㅚㅜㅡ': a=2
    return chr(44032+a*588+b*28+c)
play=lambda s,U=():[w for w in F if w[0] in {s,conv(s)} and w not in U]
into=lambda s:[w for w in F if w[-1]==s]
print('첫 단어',len(play('면')),'| 양끝 같은 단어',sum(w[0]==w[-1] for w in F),'| 두음 포함 제자리',[w for w in F if w[0]!=w[-1] and conv(w[-1])==w[0]],'| 한 음절에 둘 이상',{s for s in {w[0] for w in F} if sum(w[0]==w[-1]==s for w in F)>1})
print('맞반대 짝(X→Y, Y→X)',sum(1 for a in F for b in F if a<b and a[0]==b[-1] and a[-1]==b[0] and a[0]!=a[-1]) )
for s in '흉뽈홰긍벳': print(s,'들어옴',into(s))
for s in '짚벳넬슨꾼둑벚밑휼럼섶눙틀늬혀잎름': print(s,'나감',play(s))
rec={w[-1] for w in F}
trap=[]
for s in sorted(rec-{'면'}):
    L=[w for w in play(s) if w[-1]==s]; ex=[w for w in L if not any(t!=s and w[0] in {t,conv(t)} for t in rec)]; D=[w for w in into(s) if w not in L]
    if len(L)==1==len(ex) and len(D)==1: trap.append((D[0],L[0]))
print('언제 내도 지는 단어',len(trap),trap)
# the 29-position reply tree, walked again: replies are fixed by syllable, every legal A move is tried
REP={'벚':'벚꽃잎','밑':'밑깔이짚','삭':'삭임틀','늬':'늬치럼','혀':'혀눙','섶':'섶가랑잎','혜':'혜휼','넬':'넬슨','몽':'몽꾼','둑':'둑슨','벳':'벳짚'}
pos=[]; ended=0; loops=0
def a_turn(s,h):
    global ended,loops
    M=play(s,h); ended+=not M
    for w in M:
        x=w[-1]; U=h+(w,)
        if x in REP: r=REP[x]; assert r in play(x,U),(U,r); a_turn(r[-1],U+(r,)); continue
        l=[z for z in play(x,U) if z[-1]==x and not any(t!=x and z[0] in {t,conv(t)} for t in rec)]; assert len(l)==1,(U,l)
        if not [z for z in F if z[-1]==x and z not in U and z!=l[0]]: loops+=1
        else: pos.append((x,U,l[0]))
a_turn('면',()); print('자리',len(pos),'쌍둥이 합치면',len({(x,tuple(sorted(w if w!='면절정쟁' else '면쟁' for w in U))) for x,U,l in pos}),'음절',''.join(sorted({x for x,_,_ in pos})),'고리 정리로 끝',loops,'A가 막혀 끝',ended,'가장 긴 수순',max(len(U) for _,U,_ in pos))
def win(W,s,used=()):
    W=tuple(W); 
    @lru_cache(None)
    def f(s,u): return any(not u>>i&1 and w[0] in {s,conv(s)} and not f(w[-1],u|1<<i) for i,w in enumerate(W))
    return f(s,sum(1<<W.index(x) for x in used))
C=[('돌아오는 단어가 있음',['마마','마가','가다','다마'],'마',(),False),('고리를 다른 음절에서도 냄',['낙낙','낙락'],'낙',(),False),('고리가 이미 쓰임',['마마','마가','가다','다마'],'마',('마마',),None),('고리가 둘',['마갹마','마걱마'],'마',(),False),
 ('문이 둘: 가마가 이김',['마마','마가','가마','가다','다마'],'가',(),True),('둑슨 없음',['슨몽','몽꾼','꾼둑'],'슨',(),True),('몽꾼 없음',['슨몽','꾼둑','둑슨'],'슨',(),True),('꾼에 다른 출구',['슨몽','몽꾼','꾼둑','둑슨','꾼가'],'슨',(),True),('슨 정리',['슨몽','몽꾼','꾼둑','꾼둑꾼둑','둑슨','둑지꽝'],'슨',(),False)]
for n,W,s,u,exp in C: r=win(W,s,u); print(n,W,'받음',s,'->','승' if r else '패','OK' if exp is None or r==exp else 'MISMATCH')
W=['마마','마가','가다','다마']; print('두 문 공식 예: 고리 없는 판, 다마 있음',win(['마가','가다','다마'],'마'),' 다마 없음',win(['마가','가다'],'마'))
