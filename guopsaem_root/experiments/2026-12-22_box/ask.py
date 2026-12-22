"""python3 ask.py 초 xa '글자들+쓴단어,쓴단어[>수순 단어]' ... : 부분 판들로 규칙을 쌓은 뒤 이 자리를 푼다"""
from stair import *
def prep(L,X,extra):
    for k in range(1,len(X)):
        for Y in itertools.combinations(X,k): L.ask2([w for w in FW if w not in Y],'면')
    if extra:
        for k in range(1,len(X)):
            for Y in itertools.combinations(X,k): L.ask2([w for w in FW if w not in Y]+extra,'면')
def parse(q):
    q,_,h=q.partition('>'); a,_,e=q.partition('+'); return [nm(c) for c in a.split(',')],[w for w in e.split(',') if w],h.split()
if __name__=='__main__':
    from multiprocessing import Pool
    secs=float(sys.argv[1]); xa=sys.argv[2]
    global one
    def one(q):
        X,e,h=parse(q); L=start(min(secs,3),xa); prep(L,X,e); a=L.nb; L2=None
        t=time.time(); r='?'
        while r=='?' and time.time()-t<secs: r=L.ask2([w for w in FW if w not in X]+e+h,h[-1][-1] if h else '면')
        return q,r,'%.1f초'%(time.time()-t),L.last.split(' avg')[0].replace('mism 0 redo ',''),L.last[L.last.index(' p '):][:28]
    with Pool(3) as P:
        for r in P.imap_unordered(one,sys.argv[3:]): print(*r,flush=True)
