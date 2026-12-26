"""tidy.py : 자리 작업이 남긴, 더는 안 쓰는 계단·옮기기 파일을 5분마다 지운다(장부의 good/part 에 있는 것과 최근 것은 둔다)"""
import os,re,json,glob,time,subprocess
D=os.getcwd()+'/lp/'
while True:
    for f in glob.glob(D+'*.lj'):
        A=os.path.basename(f)[:-3]
        try: J=json.load(open(f)); cur=open(D+A+'.cur').read().strip()
        except Exception: continue
        keep=set(J['good'])|set(J.get('good2',[]))|set(J['part'].values())|{v[0] for v in J.get('res',{}).values()}; s=0
        for g in glob.glob(D+A+'[LTM]*'):
            b=os.path.basename(g); q=b.split('.')[0]; m=re.fullmatch(re.escape(A)+r'([LT])(\d+)([zgc]?)',q); mm=re.fullmatch(re.escape(A)+r'M(\w+)',q)
            try:
                if time.time()-os.path.getmtime(g)<3000: continue
            except OSError: continue
            if (m and q not in keep and (not m[3] or True)) or (mm and q!=cur and b.endswith(('.ck','.tmp'))):
                if b.endswith('.to'): continue
                
                try: s+=os.path.getsize(g); os.remove(g)
                except OSError: pass
        if s>5e7: open(D+'tidy.log','a').write(time.strftime('%H:%M ',time.gmtime(time.time()+32400))+f'{A} {s>>20}MB 지움\n')
    if subprocess.run(['pgrep','-f','[l]p/pilot.py'],stdout=subprocess.DEVNULL).returncode and time.time()-os.path.getmtime(D+'pilot.log')>1800: break
    time.sleep(300)
