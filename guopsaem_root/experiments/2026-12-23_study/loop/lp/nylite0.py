"""nylite0.py 이름 바탕 : nylite.py 가 쓸 글자 목록과 앞수를 lp/nylite.json 에 적는다(한 번만)"""
import sys,os,json; sys.path[:0]=['.','lp','cross']; import hl
A,BN=sys.argv[1:3]; e,o,n0,Y,R,KS,KL,KN,TR,V,L,rd,path=hl.load(A,BN); E=os.environ; B=[w for w in E['BLK'].split(',') if w]; pre=[e.gi[w] for w in E['PRE'].split(',')]+[g for w in B for g in [e.gi[w]]*len(e.g[e.gi[w]])]; json.dump({'Sy':list(e.S),'pre':[int(g) for g in pre]},open('lp/nylite.json','w')); print('앞수',len(pre),[e.g[g][0] for g in pre])
