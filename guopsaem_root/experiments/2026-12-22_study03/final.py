import sys; from goals import *
R='긍:긍휼 혜:혜휼 쟁:쟁기질꾼 억:억지꾼 험:험담꾼 객:객꾼 착:착즙 청:청소꾼 넬:넬슨 둑:둑슨 몽:몽생미셸'.split(); R=[(x.split(':')[1],x.split(':')[0]) for x in R]
W=reduce(D,'면')[1]; W=[w for w in W if w not in('면플란넬','면후란넬')]; g,n=replay(W,'면',R,[])
tw={'꾼둑꾼둑':'꾼둑','면절정쟁':'면쟁'}; T={}
for y,U in g: T.setdefault((y,tuple(sorted(tw.get(w,w) for w in U))),U)
if __name__=='__main__':
    print('목표',len(g),'쌍둥이 합치면',len(T),'본 자리',n)
    for (y,k),U in sorted(T.items()): print(y,' '.join(k),pred(y,U))
    from subs import sub; import subs
    acc=lambda w,s:w[0] in (s,conv(s))
    for kk in (45,48,52,56,60,64):
        L=set(sub(kk)); print('목록',kk,len(L),'없는 예약 단어',[w for w,_ in R if w not in L],end=' ')
        out=[]
        for (y,k),U in sorted(T.items()):
            if not U<=L: out.append(y+':해당없음'); continue
            V=[w for w in L if w not in U]; m=ModelV3('\n'.join(sorted(V)).encode(),len(V))
            try: v,c,_=m.position({'initial_syllable':y,'history':[]})
            except Exception: out.append(y+':?'); continue
            c,st=m.normalize(v,c)
            o='LW'[st] if st!=-1 else subprocess.run(['./t9','2','3000000','16','80','/dev/null','0'],input=text(m,v,c),capture_output=True,text=True).stdout[:1]
            out.append(y+':'+{'W':'승','L':'패','?':'못풂'}[o])
        print(' '.join(out),flush=True)
