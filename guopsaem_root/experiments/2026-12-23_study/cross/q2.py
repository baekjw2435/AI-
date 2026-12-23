import sys; sys.path.insert(0,'.'); from hub6 import *; import dumpq,time
C=Climb('./core','LIVE 400000',tt=6); C.vb=0
F7='면긍 면혜 면착 면플란넬 면후란넬 면벨벳 면흉'.split(); base=[w for w in FW if w not in F7]
print('기본',C.ask(base,'면',5))
Bw='긍휼 혜휼 쟁기꾼 둑슨 형성면 착즙 청기면 넬슨 몽꾼 몽탄면 벳짚 뽈뽈 홰홰 흉흉'.split()
for w in Bw:
    t=time.time(); r=C.ask(base+[w],'면',6); print(w,r,'%.1f'%(time.time()-t),flush=True)
    if r=='W': print('   이기는 첫 단어:',[x for x in F7 if C.ask(base+[w,x],x[-1],4)=='L'])
print('쇄(막힌 판, 꽝꽝·꽝쇄·문 단어 쓰임)')
D='꾼둑 꾼둑꾼둑 둑슨 슨몽 몽탄면 둑지꽝 꽝꽝 꽝쇄'.split(); W=open('dict.txt').read().split()
print([(x,C.ask(list(FW)+D+[x],x[-1],3)) for x in W if x[0]=='쇄'])
D='꾼둑 꾼둑꾼둑 둑슨 슨몽 몽탄면 둑지꽝 꽝꽝 꽝쇄'.split()
dumpq.save(C.L,C.LOG,'cross/q2')
