"""mrg.py 새이름 바탕 증명(이름표용) 묶음.. : 묶음들을 하나로 합친다(근거까지)"""
import sys,os
o,base,cert=sys.argv[1:4]; os.environ['LIB']=','.join(sys.argv[4:]); sys.argv=['x','zmrg%d'%os.getpid(),'1',cert,'1','zz',base]
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); P('합침',o,len(Lib.Y),'저장',tailsave(0,o))
