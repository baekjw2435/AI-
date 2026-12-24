"""togive.py 묶음 큰계산 번호 : lp/묶음.lib.xz 의 상자를 도는 climb14가 받아 갈 꾸러미 lp/큰계산.add.번호.pkl 로 바꿔 놓는다"""
import sys,lzma,pickle,struct,os
o,big,n=sys.argv[1:4]; y,r,c,k=pickle.load(lzma.open(f'lp/{o}.lib.xz','rb')); q=[struct.unpack('<%dI'%(len(z)//4),z) for z in k]
f=f'lp/{big}.add.{int(n):05d}'; pickle.dump({i:(y[i],r[i],c[i],[(t[z],t[z+1]) for z in range(0,len(t),2)]) for i,t in enumerate(q)},open(f+'.tmp','wb'),4); os.replace(f+'.tmp',f+'.pkl')
