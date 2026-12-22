from e3 import *
import grow
for k in (20,24,28,29,30,31,32):
    W=grow.sub(k); 
    try: r=subprocess.run(['./t1','3','10000000','1'],input=inp(W,'면'),capture_output=True,timeout=9).stdout.decode()
    except subprocess.TimeoutExpired: r='timeout'
    print(k,len(W),r.strip(),flush=True)
