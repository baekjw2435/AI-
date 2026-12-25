"""stf.py 이름 묶음크기 "막아도 되는 단어(쉼표)" 나올파일 : 멈춘 계단의 남은 묶음을 단계 파일로 다시 나눈다. 실패한 덩어리는 반으로, 실패한 낱개는 뒤로, 막아도 되는 것은 맨 뒤로"""
import sys,os
n,c,blk,o=sys.argv[1:5]; c=int(c); L='lp/'; blk=set(blk.split(',')); st=[l.split()[1:] for l in open(L+n+'.st')]; rest=[int(i) for i in open(L+n+'.ck.rest').read().split()]; f={}
for l in open(L+n+'.err',errors='replace'):
    if l.startswith('## 묶음'):
        q=l.split(); i=int(q[2]); i and f.__setitem__(i,q[3]=='?')
nm=lambda g:g.split('/')[0]; ok=[g for i in rest if not f.get(i) for g in st[i-1]]; new=[]; one=[]
for i in rest:
    if f.get(i):
        s=st[i-1]
        if len(s)==1: one.append(s)
        else: h=(len(s)+1)//2; new+=[s[:h],s[h:]]
need=[g for g in ok if nm(g) not in blk]; no=[g for g in ok if nm(g) in blk]
S=[[g for g in s if nm(g) not in blk] for s in new]; no+=[g for s in new for g in s if nm(g) in blk]; S=[s for s in S if s]+[need[i:i+c] for i in range(0,len(need),c)]+[s for s in one if nm(s[0]) not in blk]; no+=[s[0] for s in one if nm(s[0]) in blk]
S+=[no[i:i+c] for i in range(0,len(no),c)]; open(o,'w').write('\n'.join(' '.join(nm(g) for g in s) for s in S)+'\n'); print(n,'남은',len(rest),'필요한 단계',len(S)-(len(no)+c-1)//c,'모두',len(S))
