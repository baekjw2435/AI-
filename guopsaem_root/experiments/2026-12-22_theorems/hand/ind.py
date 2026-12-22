from add2 import *; from sv import val
base=[w for w in F if w not in X]; big=open('L_big.txt').read().split()
for nm,L in (('2909',base),('2919',big)):
    for fl in '01':
        try: r=subprocess.run(['./t1',fl,'100000000','1'],input=inp(L,'면'),capture_output=True,timeout=9).stdout.decode().strip()
        except subprocess.TimeoutExpired: r='timeout'
        print(nm,'rules flag',fl,r,flush=True)
print('existing solver_v6 on 2909:',val(base,'면',9))
