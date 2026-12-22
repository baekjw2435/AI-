s=open('t9.cpp').read()
a="  vector<int> touched; vector<char> in;\n"; assert s.count(a)==1
s=s.replace(a,a+r'''
  // number of replies that stay missing when only replies creating at most tau new needs are taken
  int missing(int tau){ int miss=0; vector<char> given(K,0); for(int it=0;it<200;it++){ int by=-1,be=-1; long bc=1L<<60; bool any=false;
      for(size_t i=0;i<touched.size();i++){ int y=touched[i]; if(given[y]) continue; int n=need(y); if(n<=0) continue; any=true; for(int e:outE[y]) if(okReply(y,e)){ long k=cost(y,e)*64+min<int>(63,M(tgt[e]).size()); if(k<bc){bc=k;by=y;be=e;} } }
      if(!any) return miss; if(by<0||bc/64>tau){ for(size_t i=0;i<touched.size();i++){ int y=touched[i]; if(!given[y]&&need(y)>0){ given[y]=1; miss+=need(y);} } return miss; }
      int y=by,e=be,p=tgt[e]; bool lp=p==y; resv[e]++; Rn[y]++; R.push_back({e,y}); if(lp) mode[y]=1; open(p,1); for(auto&x:M(p)) if(!in[x.first]){in[x.first]=1;touched.push_back(x.first);} if(!in[p]){in[p]=1;touched.push_back(p);} }
    return miss+5; }
  void init(int cu,const V&cc){ c=&cc; cur=cu; b.assign(K,0);Rn.assign(K,0);D.assign(K,0);mode.assign(K,0);resv.assign(E,0);R.clear();mtok.assign(K,0);mt.resize(K);tmp.assign(K,-1);touched.clear();in.assign(K,0);steps=0;
    reach.assign(K,0); reach[cur]=1; vector<int> q{cur}; for(size_t i=0;i<q.size();i++) for(auto&x:M(q[i])) if(!reach[x.first]){reach[x.first]=1;q.push_back(x.first);}
    open(cur,1); for(auto&x:M(cur)) {in[x.first]=1;touched.push_back(x.first);} }
  int miss(int cu,const V&cc){ int m=1000; for(int tau=0;tau<=3;tau++){ init(cu,cc); m=min(m,missing(tau)); if(!m) break; } return m; }
''')
a="unsigned a,b; if(p==0){a=A_;b=1;}"; assert s.count(a)==1
s=s.replace(a,"unsigned a,b; if(p==0){a=A_;b=1; if(AL){ int m=PL_.miss(cur,c); b=1+(unsigned)(AL*m); }}")
s=s.replace("int PB=60;","int PB=60; double AL=0;"); s=s.replace("if(a>6)PB=atoi(b[6]);","if(a>6)PB=atoi(b[6]); if(a>7)AL=atof(b[7]);")
open('t10.cpp','w').write(s)
