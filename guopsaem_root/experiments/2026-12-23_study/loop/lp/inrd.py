import sys,os
sys.argv=['x','zinr','1','el_12','1','zz','lp/d0.txt']; os.environ['LIB']=''
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
inr=[g for g in B.g if g[0][-1]=='락' and g[0] not in ('락막락','낙락')]; print(len(inr),len(B.S),len(B.g),[g[0] for g in inr])
open('lp/inrd.txt','w').write(','.join(w for g in inr for w in g))
print('락에서',[g[0] for g in B.g if any(x in g[0][:1] for x in '락낙')]); print('톤에서',[g for g in B.g if g[0][0]=='톤'],'창에서',[g for g in B.g if g[0][0]=='창'],'팡',[g for g in B.g if g[0][0]=='팡'],'면',[g for g in B.g if g[0][0]=='면'])
