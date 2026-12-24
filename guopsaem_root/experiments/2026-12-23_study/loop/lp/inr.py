import sys,os
sys.argv=['x','zinr','1','sa_0','1','zz','lp/rsh.txt']; os.environ['LIB']=''
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
inr=[g for g in B.g if g[0][-1]=='락' and '춤가락' not in g]; print(len(inr),inr)
open('lp/inr.txt','w').write(','.join(w for g in inr for w in g if g[0] not in ('락막락','낙락')))
print('락에서',[g for g in B.g if any(x in g[0][:1] for x in '락낙')])
