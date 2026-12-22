from e3 import *
import grow
for m in '2':
  for k in (24,28,29,30,31,32):
    W=grow.sub(k); 
    try: r=subprocess.run(['./t1','3','10000000',m],input=inp(W,'면'),capture_output=True,timeout=9).stdout.decode()
    except subprocess.TimeoutExpired: r='timeout'
    print(m,k,len(W),r.strip(),flush=True)
