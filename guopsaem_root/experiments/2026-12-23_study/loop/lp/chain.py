"""chain.py 바탕 살릴단어 "쓴 단어" 글자들 : 닫힘으로 안 정해진 글자에서 안 정해진 글자로 가는 살아 있는 단어만 보인다"""
import sys; exec(open('lp/stmod.py').read()); u=set(used0)|set(blk); M,out,how=marks(u)
for y in sys.argv[4]:
    print(y,'=',{0:'짐',1:'이김',None:'?'}[M.get(y)],how.get(y,''),'| 나감',' '.join(w for w in out[y] if w[-1] not in M),'| 들어옴',' '.join(w for w in acc if w[-1]==y and w not in u and any(s not in M for s in acc[w])))
