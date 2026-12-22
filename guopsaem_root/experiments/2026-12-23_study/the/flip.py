"""flip.py 'X' 'D' : v(X;D)와, 한 단어를 더 쓰면 뒤집히는 단어들"""
from sup import *
L.sett(2)
def flips(X,D):
    r,k,g=sup(U(X,D)); o=[]
    for ws,lb in k:
        f=[w for w in ws if w not in D and w[0]!='면']
        if len(f)>lb or not f: 
            if len(f)>lb: continue
        for w in f[:1]:
            r2=L.ask2(U(X,D+[w]),'면')
            if r2!=r: o.append(w+('' if r2!='?' else '?'))
    return r,len(k),o
if __name__=='__main__':
    for a in sys.argv[1:]:
        X,_,D=a.partition('+'); print(a,*flips(X,D.split()),flush=True)
