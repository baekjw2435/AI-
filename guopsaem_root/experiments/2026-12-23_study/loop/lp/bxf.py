"""bxf.py : 상자 파일(.ck)을 빌려 줄 모양(.sbx)으로 바꾼다. 큰 것은 모든 작업이 하나를 같이 쓴다"""
import os,struct
def share(b):
    big=os.path.getsize(f'lp/{b}.ck')>50e6; t=f'lp/{b}.sbx'
    if big and os.path.exists(t) and os.path.getmtime(t)>=os.path.getmtime(f'lp/{b}.ck'): return t,True
    w=f'lp/{b}.{os.getpid()}.sbt'
    with open(f'lp/{b}.ck','rb') as h, open(w,'wb') as f:
        h8=h.read(12); m=struct.unpack('<i',h8[:4])[0]; f.write(struct.pack('<i',2)+h8[4:12]*2); h.seek(4+8*m)
        while True:
            z=h.read(1<<24)
            if not z: break
            f.write(z)
    if big: os.replace(w,t); return t,True
    return w,False
