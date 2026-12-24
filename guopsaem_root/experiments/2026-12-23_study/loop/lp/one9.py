import sys,os
s=open('lp/eng.py').read(); exec(s); base,B,y,p,T=sys.argv[1:6]; t=open(f'lp/{base}').read().strip(); hd=t[1:].split(',')[0].split('.'); ded=[w for w in t.split(',')[1:] if w]; ded+=[w for w in acc if w[0]=='면' and w[1:] not in hd]
B0=ded+[w for w in B.split(',') if w and w not in ded]; e=Eng(B0,os.environ['EXEP'],float(T)); r=e.ask2(B0+[w for w in p.split(',') if w],y); print(r,e.last[:330]); e.p.kill()
