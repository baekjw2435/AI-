import sys; from final import *; import subs; from subs import order
acc=lambda w,s:w[0] in (s,conv(s)); F=open('dict.txt').read().split(); add=set('셸즙청락벅뻑')
for kk in (26,30,34,39,42,45,48,56):
    K=set(order[:kk])|add; L=[w for w in F if w[-1] in K and any(acc(w,s) for s in K)]; S=set(L); out=[]
    for (y,k),U in sorted(T.items()):
        if y not in '락': continue
        if not U<=S: out.append('해당없음'); continue
        V=[w for w in L if w not in U]; m=ModelV3('\n'.join(V).encode(),len(V)); v,c,_=m.position({'initial_syllable':y,'history':[]}); c,st=m.normalize(v,c)
        o='LW'[st] if st!=-1 else subprocess.run(['./t9','4','4000000','16','80','/dev/null','0'],input=text(m,v,c),capture_output=True,text=True).stdout[:1]
        out.append({'W':'승','L':'패','?':'못풂'}[o])
    print('음절',len(K),'단어',len(L),'락 목표:',' '.join(out),flush=True)
