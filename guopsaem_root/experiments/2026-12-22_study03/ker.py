"""two-first-word game {벚, 사}: values of the positions after the first few forced plies (solver, seconds each)."""
import sys; S=sys.argv[1].split(','); secs=sys.argv[2]; lines=[l.split() for l in sys.argv[3:]]; sys.argv=['x','2',secs,'0']
exec(open('pairs.py').read().split("if __name__")[0]); from facts2 import conv
F2=[w for w in F if w not in ALL or w in S]
def val(h):
    U=set(h); y=h[-1][-1]; W=[w for w in F2 if w not in U]; m=ModelV3('\n'.join(W).encode(),len(W)); s,c,_=m.position({'initial_syllable':y,'history':[]}); c,st=m.normalize(s,c)
    if st!=-1: return 'LW'[st],0
    o=subprocess.run(['./t10',secs,'5000000','16','80','/dev/null','0'],input=text(m,s,c),capture_output=True,text=True).stdout; return o[0],o[1:60]
if __name__=='__main__':
    with Pool(1) as P:
        for h in lines:
            y=h[-1][-1]; R=[w for a in {y,conv(y)} for w in F2 if w[0]==a and w not in h]
            for r,v in zip(R,P.imap(val,[h+[r] for r in R])): print(' '.join(h),'|',r,'→ 받는 쪽',v[0],v[1],flush=True)
