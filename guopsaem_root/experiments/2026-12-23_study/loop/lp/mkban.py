"""lp/coreP2.cpp -> lp/coreB.cpp : 정한 단어 묶음(BG)을 두는 수의 첫 반증수에 BP를 더해 나중에 보게 한다(답의 뜻은 그대로)."""
s=open('lp/coreP2.cpp').read()
def R(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:80],c); s=s.replace(a,b)
R("float SF=1; double EPS=1.25;","u32 BP=0; vector<u8> BGv; inline u32 hpen(int y,int g){ return (BP&&!BGv.empty()&&BGv[g])?BP:0; }\nfloat SF=1; double EPS=1.25;")
R("if(b<0) prior(z,o,x.k,x.p,x.d); back(s);","if(b<0){ prior(z,o,x.k,x.p,x.d); x.d+=hpen(y,x.g); } back(s);")
R("prior(z,x.mob,sm64(K+x.g),x.p,x.d); } inc(x.g); return b; };","prior(z,x.mob,sm64(K+x.g),x.p,x.d); x.d+=hpen(y,x.g); } inc(x.g); return b; };")
R("prior(z,x.mob,sm64(K+x.g),x.p,x.d); inc(x.g); }","prior(z,x.mob,sm64(K+x.g),x.p,x.d); x.d+=hpen(y,x.g); inc(x.g); }")
R('else if(s=="XMIN") XMIN=x;','else if(s=="XMIN") XMIN=x; else if(s=="BP") BP=x; else if(s=="BG"){ if(BGv.empty()) BGv.assign(E,0); BGv[(int)x]=1; }')
open('lp/coreB.cpp','w').write(s)
