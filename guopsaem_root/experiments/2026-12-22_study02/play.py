import sys
from cmp import *
def go(path,s,h,args):
    F=open(path).read().split(); m=ModelV3('\n'.join(F).encode(),len(F)); v,c,_=m.position({'initial_syllable':s,'history':h}); c,st=m.normalize(v,c)
    return subprocess.run(['./play']+args,input=text(m,v,c),capture_output=True,text=True).stdout
if __name__=='__main__': print(sys.argv[2:],go(sys.argv[1],'면',[],sys.argv[2:]))
