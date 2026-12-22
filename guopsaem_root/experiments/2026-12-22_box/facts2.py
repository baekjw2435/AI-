from functools import lru_cache
F=open('dict.txt').read().split()
def conv(s):
    n=ord(s)-44032; a,b,c=n//588,n%588//28,n%28; V='ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'[b]
    if a==5 and V in 'ㅑㅕㅖㅛㅠㅣ' or a==2 and V in 'ㅕㅛㅠㅣ': a=11
    elif a==5 and V in 'ㅏㅐㅗㅚㅜㅡ': a=2
    return chr(44032+a*588+b*28+c)
SY={w[-1] for w in F}|{'면'}
play=lambda s,U=():[w for w in F if w[0] in {s,conv(s)} and w not in U]
into=lambda s:[w for w in F if w[-1]==s]
if __name__=='__main__':
    for x in '흉뽈홰':
        print(x,'밖에서',[w for w in into(x) if w[0]!=x],'고리',[w for w in into(x) if w[0]==x],'그 밖에 나감',len([w for w in play(x) if w[-1]!=x]),'두음으로 바뀜',conv(x)!=x,'이 글자로 시작 가능한 다른 받은 음절',[s for s in SY if s!=x and conv(s)==x])
    print('벳 들어옴',into('벳'),'짚 나감',play('짚'),'짚 들어옴',into('짚'))
    def legal(h,s='면'):
        U=[]
        for w in h:
            assert w in play(s,U),(w,s); U.append(w); s=w[-1]
        return s,U
    s,U=legal('면착 착빙 빙설턴넬 넬슨 슨몽 몽탄면 면플란넬'.split()); print('예시 이력 뒤',s,'낼 단어',play(s,U),'낸 사람','A' if len(U)%2 else 'B')
    s,U=legal('면플란넬 넬슨 슨몽 몽꾼 꾼둑꾼둑 둑슨'.split()); print('면플란넬 줄',s,play(s,U)); print('묶음',len({w[-1] for w in play('면')}))
    def win(W,s):
        @lru_cache(None)
        def f(s,u): return any(not u>>i&1 and w[0] in {s,conv(s)} and not f(w[-1],u|1<<i) for i,w in enumerate(W))
        return f(s,0)
    print('네 단어 반례 가:',win(('가가','가나','나다','다가'),'가'),'| 고리가 둘이면 마:',win(('마갹마','마걱마'),'마'))
