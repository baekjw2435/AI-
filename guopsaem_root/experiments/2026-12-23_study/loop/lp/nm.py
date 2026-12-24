"""nm.py 기록 [바탕] : '긴 글자 답 초 무리,..' 줄을 단어로 풀어 쓴다"""
import sys,os
fn=sys.argv[1]; base=sys.argv[2] if len(sys.argv)>2 else 'lp/root17.txt'; k=int(sys.argv[3]) if len(sys.argv)>3 else 12
sys.argv=['x','nmz','1','pb6','1','zz',base]
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
S=list(B.S)
for l in [l for l in open(fn,errors='ignore') if l.startswith('긴 ')][-k:]:
    f=l.split(); ids=[int(x) for x in (f[4] if len(f)>4 else '').split(',') if x]; print(S[int(f[1])],f[2],f[3],len(ids),' '.join('/'.join(G[g]) if len(G[g])<3 else G[g][0]+'..' for g in ids))
