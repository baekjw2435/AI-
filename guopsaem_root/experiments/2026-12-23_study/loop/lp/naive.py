"""'고리가 남은 글자는 승' + 닫힘 예측을, 전부 풀린 N판 k형(252글자)과 a형의 풀린 부분에 대조"""
import sys,re; sys.path[:0]=['lp','cross']; from eo import W,Sy,acc,du,collections
def pred(used,fix,loops=True):
    us=set(used); al=[w for w in W if w not in us]; ex={s:[w for w in al if s in acc[w]] for s in Sy}; val=dict(fix); why={}
    def run():
        ch=True
        while ch:
            ch=False
            for s in Sy:
                if s in val: continue
                if any(val.get(w[-1])=='L' for w in ex[s]): val[s]='W'; ch=True
                elif all(val.get(w[-1])=='W' for w in ex[s]): val[s]='L'; ch=True
    run(); base=dict(val)
    if loops:
        for s in Sy:
            if s not in val and sum(w[-1]==s for w in ex[s])%2==1: val[s]='W'; why[s]='고리'
        run()
    return val,base,why,ex
NM=[w for w in W if w[-1]=='면' or w[0]=='면']; G=['꾼둑','둑슨','슨몽','둑지꽝','꽝쇄','꽝꽝']
def cmp(nm,used,true):
    v,b,why,ex=pred(used,{}); c=collections.Counter(); bad=[]
    for s,t in true.items():
        k='닫힘' if s in b else '고리' if s in why else '고리 뒤 닫힘' if s in v else '미정'; c[k,'맞음' if v.get(s)==t else '틀림' if s in v else '-']+=1
        if s in v and v[s]!=t: bad.append(s+t)
    print(nm,dict(c),'틀린 글자(진짜 값)',' '.join(bad)[:200]); return v,b,why,ex
if __name__=='__main__':
    L='갭곽괘궐깝꽈꽝꽤꾼끔끗넷눙닢돔둑듬듯땜뚬뚱럼럽렘렛롕룸룽맛뮈밖볕빅샷섶셸슥슨슴앗잎젤즌즙즛짚짱찟찾칭컵턴템톄톤틀틈틱펙폄푀핀핍혀휼'; q=open('lp/nk.q').read().split('\n'); T={l.split()[0]:l.split()[1] for l in q if l}
    cmp('k형',NM+G+['꾼둑꾼둑'],T); v,b,why,ex=pred(NM+G,{}); print('a형 예측: 승',sum(x=='W' for x in v.values()),'패',sum(x=='L' for x in v.values()),'미정',[s for s in Sy if s not in v],'| 패:',''.join(s for s in v if v[s]=='L'))
    for y,u in (('객',['객객']),('첩',['첩첩','객첩']),('름',['늠름']),('균',['늠름','늠균']),('쇄',['쇄쇄']),('쇄',[])):
        for nm,ad in (('a',[]),('k',['꾼둑꾼둑'])): v2,*_=pred(NM+G+ad+u,{}); print('  ',nm,y,'+'.join(u),'예측',v2.get(y),end=' ')
    print()
