"""drvsave.py 임시이름 N 바탕증명 0 새묶음 바탕 도는이름 : 도는 drv.py의 풀이기를 멈춰 내보낸 상자를 묶음으로 저장한다"""
import sys,signal,os,subprocess
run=sys.argv.pop(7)
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
def sh(c): return subprocess.run(['bash','-c',c],capture_output=True,text=True).stdout.split()
par=[int(x) for x in sh(f'pgrep -f "lp/drv2?.py {run} "')]; cores=[]
for p in par: cores+=[int(x) for x in sh(f'pgrep -P {p}')]
cores=[c for c in cores if 'coreP12' in open(f'/proc/{c}/cmdline').read()]
def pid(c): return int([x for x in open(f'/proc/{c}/environ').read().split('\0') if x.startswith('PARID=')][0][6:])
cores.sort(key=pid); print('부모',par,'풀이기',cores,flush=True); assert len(cores)==N and [pid(c) for c in cores]==list(range(N))
for p in par: os.kill(p,signal.SIGSTOP)
class X: pass
C=X(); C.E=[]
for c in cores:
    e=X(); e.p=X(); e.p.stdin=open(f'/proc/{c}/fd/0','w'); e.p.stdout=open(f'/proc/{c}/fd/1','r'); C.E.append(e); os.kill(c,signal.SIGUSR1)
for e in C.E: # 이미 멈춘 풀이기(AGAIN)면 짧은 물음을 보내 답이 올 때까지 읽는다
    if ev('AGAIN'):
        e.p.stdin.write(f"-2 0.01\n{B.ix['면']} 0\n"); e.p.stdin.flush()
        while True:
            l=e.p.stdout.readline()
            if l[:1] in '?WL': break
    else: l=e.p.stdout.readline()
    print(l[:60].strip(),flush=True)
OFF=0; Lib.put({}); EXT=Proof(); EXT.Y=[]; EXT.R=[]; EXT.CS=[]; EXT.KD=[]; rt=[]
for j in range(N):
    a=np.memmap(f'/dev/shm/{run}.{j}',dtype=np.uint32,mode='r'); e=int(a[0])|int(a[1])<<32; a=a[16:16+e]; i=0
    while i<e: rt.append((j,int(a[i]))); i+=3+int(a[i+2])
print('내보낸 것',len(rt),flush=True); a=Lib.put(dump(EXT,rt,True,True)[0],True); n=tailsave(0,out); print('묶음 저장',out,a,n,flush=True)
for c in par+cores: os.kill(c,signal.SIGKILL)
for f in glob.glob(f'/dev/shm/{run}.*'): os.remove(f)
