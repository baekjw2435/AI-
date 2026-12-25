"""core.py 막을것(파일/빈칸) "쓴 단어" 글자 : 정적으로 정해지는 글자(W/L)를 빼고 남는 핵심 판의 크기"""
import sys,os,collections; sys.path[:0]=['.','lp','cross']; import eng
class P0:
    def __init__(s,*a,**k): s.stdin=s; s.stdout=s
    def write(s,x): pass
    def flush(s): pass
    def readline(s): return ''
eng.subprocess.Popen=P0; e=eng.Eng([],'x',secs=1,tt=6,opts='')
def run(BLK,U,y,show=0):
    left={i:len(g) for i,g in enumerate(e.g)}
    for w in BLK: left[e.gi[w]]=0
    for w in U: left[e.gi[w]]-=1
    out=collections.defaultdict(set)
    for i,g in enumerate(e.g):
        if left[i]>0:
            for c in {c for w in g for c in eng.acc[w]}:
                if c in e.ix: out[e.ix[c]].add(i)
    end={i:e.ix[g[0][-1]] for i,g in enumerate(e.g) if g[0][-1] in e.ix}
    val={}
    ch=True
    while ch:
        ch=False
        for s in range(len(e.S)):
            if s in val: continue
            o=[i for i in out[s] if val.get(end.get(i,-1),'L' if end.get(i,-1)<0 else None)!='W']
            if any(end.get(i,-1)<0 or val.get(end[i])=='L' for i in o): val[s]='W'; ch=True
            elif not o: val[s]='L'; ch=True
    seen={e.ix[y]}; st=[e.ix[y]]; ws=set()
    while st:
        s=st.pop()
        if s in val: continue
        for i in out[s]:
            t=end.get(i,-1)
            if val.get(t)=='W' or t<0: continue
            ws.add(i)
            if t not in seen: seen.add(t); st.append(t)
    lv=[s for s in seen if s not in val]; print(y,'값' if e.ix[y] in val else '미정',val.get(e.ix[y],''),'산 글자',len(lv),'산 묶음',len(ws),'정해진 W',sum(v=='W' for v in val.values()),'L',sum(v=='L' for v in val.values()))
    return out,val,end,lv,ws
if __name__=='__main__':
    A=[w for w in os.environ['BLKA'].split(',') if w]; PRE=os.environ['PRE'].split(','); q='형형,형개이삭,삭둑,둑지꽝'.split(',')
    print('묶음',len(e.g),'글자',len(e.S))
    for nm,bl in (('막은 판',A),('온전한 판',[])):
        print(nm); run(bl,PRE,'형'); r1=run(bl,PRE+q+['꽝쇄'],'쇄'); r2=run(bl,PRE+q+['꽝꽝','꽝쇄'],'쇄')
    out,val,end,lv,ws=r2
    print('세계2에서 이기는 글자',''.join(e.S[s] for s in sorted(val) if val[s]=='W')); print('지는 글자',''.join(e.S[s] for s in sorted(val) if val[s]=='L'))
    for c in '쇄락낙면': print(c,[e.g[i][0] for i in out[e.ix[c]] if i in ws])
