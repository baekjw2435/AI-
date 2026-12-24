"""seed0.py 이름 1 - 초 새증명서 바탕 : 환경 QY=글자 BLK=막을단어,.. 바탕 판에서 BLK를 막고 풀이기로 풀어 첫 증명서를 만든다(되살리기의 출발점)"""
import sys
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
y=ev('QY'); U=[w for w in ev('BLK').split(',') if w and w not in inb]; EXT=Proof(); EXT.Y=[]; OFF=0; Lib.put({}); C=Cores(None,None); t1=time.time()
x=C.ask(0,B.ix[y],[gi[w] for w in U if w in gi],T); P(y,x,f'{time.time()-t1:.1f}초','막은',len(U))
if x[0]!='?': pf=build(dump(EXT,(0,x[1])),y,U,x[0],True); p=write(pf,out); P('상자',len(pf.Y),'막은',pf.nblk,p.communicate()[0].strip())
C.stop()
