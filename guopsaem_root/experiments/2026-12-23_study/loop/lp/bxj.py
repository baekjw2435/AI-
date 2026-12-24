"""bxj.py 이름 1 증명서 0 새묶음 바탕 : LIB에 실은 묶음 위에 lp/이름.bx의 나눈 상자를 모두 얹어, 더해진 것과 근거만 lp/새묶음.lib.xz로 저장한다 (PYTHONHASHSEED=0으로 돌릴 것)"""
import sys,pickle,zlib
s=open('lp/climb14.py').read(); s=s[:s.index("if __name__=='__main__':")]; exec(s)
seed(); NS=len(Lib.Y); D0=f'lp/{nm}.bx'; F=sorted(f for f in os.listdir(D0) if f.endswith('.pkl')); op=lambda f:lzma.open(f,'rb') if open(f,'rb').read(6)==b'\xfd7zXZ\0' else open(f,'rb')
for rd in range(4):
    late=[]
    for f in F:
        try: L=pickle.loads(zlib.decompress(open(f'{D0}/{f}','rb').read()))
        except Exception as e: P('못 읽음',f,repr(e)[:60]); continue
        if any(not t and v not in Lib.key for _,_,_,kd in L for g,t,v in kd): late.append(f); continue
        ix=[]; new=[]
        for y,r,c,kd in L:
            h=hash((y,r,c)); i=Lib.key.get(h)
            if i is None: i=Lib.key[h]=len(Lib.Y); Lib.Y.append(y); Lib.R.append(r); Lib.CS.append(c); Lib.KD.append(None); new.append((i,kd))
            ix.append(i)
        for i,kd in new: Lib.KD[i]=tuple(v for g,t,q in kd for v in (g,ix[q] if t else Lib.key[q]))
    F=late
    if not F: break
P('못 얹은 파일',len(F),'더해진 상자',len(Lib.Y)-NS,'저장',tailsave(NS,out))
