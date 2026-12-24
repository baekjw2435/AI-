"""dep.py 증명 바탕 단어파일 : 막은 단어 묶음마다 기대는 상자 수. 줄마다 '수 단어,단어..'"""
import sys,os
cert,base,wf=sys.argv[1:4]; sys.argv=['x','zdep%d'%os.getpid(),'1',cert,'1','zz',base]; os.environ['LIB']=''
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
pf=parse(cert); W=set(open(wf).read().strip().split(','))
for w in pf.free: w in W and print('@',0,w)
for g in sorted(pf.rep,key=lambda g:len(pf.dep[g])):
    ws=[w for w in pf.ws[g] if w in W]; ws and print('@',len(pf.dep[g]),','.join(ws))
