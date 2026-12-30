"""bcnt.py 이름 바탕 : 저장본에서 바탕 자리만 세어 남은 수를 낸다(나눠서 더한 자리는 뺀다)"""
import sys,os; import numpy as np; sys.path[:0]=['.','lp','cross']; import hl
e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(sys.argv[1],sys.argv[2]); a=(L==1)&(V<0); print('바탕 남은',int(a[:n0].sum()),'더한 자리 남은',int(a[n0:].sum()))
