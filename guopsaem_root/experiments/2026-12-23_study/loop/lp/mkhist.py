"""lp/coreP2.cpp -> lp/coreQ.cpp : 이긴 수 기록(HW>0): 글자마다 이긴 증명에 쓰인 수를 세어, 적게 쓰인 수의 첫 반증수를 키운다"""
s=open('lp/coreP2.cpp').read()
def R(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:80],c); s=s.replace(a,b)
R("float SF=1; double EPS=1.25;","float HW=0; vector<float> HC,HM_; inline u32 hpen(int y,int g){ if(HW<=0) return 0; float m=HM_[y]; if(m<3) return 0; return (u32)(HW*log2f((m+2)/(HC[(size_t)y*E+g]+2))); } inline void hadd(int y,int g){ if(HC.empty()){ HC.assign((size_t)S*E,0); HM_.assign(S,0); } float&v=HC[(size_t)y*E+g]; v+=1; if(v>HM_[y]) HM_[y]=v; }\nfloat SF=1; double EPS=1.25;")
R("inMid=true; res={0,INF,solvedW(y,g,b)};","inMid=true; int wb=solvedW(y,g,b); if(!KD[wb].empty()) hadd(y,KD[wb][0].first); res={0,INF,wb};")
R("if(b<0) prior(z,o,x.k,x.p,x.d); back(s);","if(b<0){ prior(z,o,x.k,x.p,x.d); x.d+=hpen(y,x.g); } back(s);")
R("prior(z,x.mob,sm64(K+x.g),x.p,x.d); } inc(x.g); return b; };","prior(z,x.mob,sm64(K+x.g),x.p,x.d); x.d+=hpen(y,x.g); } inc(x.g); return b; };")
R("prior(z,x.mob,sm64(K+x.g),x.p,x.d); inc(x.g); }","prior(z,x.mob,sm64(K+x.g),x.p,x.d); x.d+=hpen(y,x.g); inc(x.g); }")
R('else if(s=="XMIN") XMIN=x;','else if(s=="XMIN") XMIN=x; else if(s=="HW") HW=x;')
R("inMid=false; void learn","inMid=false; void learn") 
s=s.replace("bias.assign(S,0);","bias.assign(S,0); HC.assign((size_t)S*E,0); HM_.assign(S,0);",1)
open('lp/coreQ.cpp','w').write(s)
