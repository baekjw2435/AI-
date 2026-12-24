"""domgen.py 이름 새이름 [K] : gen 파일에서 덮이는 상자를 뺀다"""
import sys,pickle,struct,subprocess
a,o=sys.argv[1:3]; Y,R,CS,SRC=pickle.load(open(f'lp/{a}.gen','rb')); t=[str(len(Y))]
for y,r,c in zip(Y,R,CS):
    f=struct.unpack(f'<{len(c)//4}I',c); t.append(f"{y} {r} {len(f)} "+' '.join(f"{x&0xffff} {x>>16&255} {999 if x>>24==255 else x>>24}" for x in f))
p=subprocess.run(['lp/dom'],input='\n'.join(t)+'\n',capture_output=True,text=True); print(p.stderr.strip()); ix=[int(x) for x in p.stdout.split()]
pickle.dump(([Y[i] for i in ix],[R[i] for i in ix],[CS[i] for i in ix],[SRC[i] for i in ix]),open(f'lp/{o}.gen','wb'),protocol=4)
