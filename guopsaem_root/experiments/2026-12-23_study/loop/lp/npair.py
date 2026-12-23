"""'고리=승' 어림으로 문 뒤 판(가정 없음)의 면/몽 값을 예측해 풀린 것과 대조. 0~3개, 그리고 전부 남은 판"""
import sys,itertools; sys.path[:0]=['lp','cross']; from naive import *
FW=[w for w in W if w[0]=='면']; D=['꾼둑','둑슨','슨몽']; q=[l.split() for l in open('lp/mong4.q').read().split('\n') if l]; T={(l[0],frozenset(l[2:])):l[1] for l in q}
c=collections.Counter(); hard=collections.Counter(); wr=[]
for k in (0,1,2):
    for Y in itertools.combinations(FW,k):
        u=[w for w in FW if w not in Y]+D; v,*_=pred(u,{}); 
        for y in '면몽':
            t=T.get((y,frozenset(u)))
            if t: c[y,t,v.get(y,'?')]+=1; (v.get(y)!=t and y=='면') and wr.append('+'.join(w[1:] for w in Y)+(v.get(y) or '?'))
            else: hard[y,v.get(y,'?')]+=1
print('풀린 판 (글자, 진짜, 예측):',dict(c)); print('어긋남',wr[:20]); print('안 풀린 36판 예측:',dict(hard)); v,*_=pred(D,{}); print('17개 다 남음: 면',v.get('면'),'몽',v.get('몽'),'꾼',v.get('꾼'),'둑',v.get('둑'),'꽝',v.get('꽝')); v,*_=pred([],{}); print('처음 판: 면',v.get('면'),'꾼',v.get('꾼'),'몽',v.get('몽'))
