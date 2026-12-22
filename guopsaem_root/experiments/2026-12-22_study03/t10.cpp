// exact df-pn on the same game as t1 (rules: cancellation, static labels, odd-loop theorem incl. even-component form, one-door rule) with skeleton-based first guesses.
// input: "K E cur" + E lines "ns s.. t count".  args: seconds, node limit
#include <bits/stdc++.h>
using namespace std; typedef unsigned char B; typedef vector<B> V; typedef unsigned __int128 H;
int K,E; vector<vector<int>> src; vector<int> tgt; vector<vector<int>> outE; 
static mt19937_64 rg(12345); vector<array<H,64>> zob; vector<H> zc;
int stampv=0; vector<int> pairIdx,pairStamp;
struct Work{ vector<char> r; vector<int> q,eff,lab,head; };
// normalize as t1::norm with flags 3, faster containers. returns 0 L,1 W,-1 open (c reduced to live core)
int norm(int cur,V&c){
  static vector<int> eff,q,lab,idx,low,comp,st,nl,col,inw,cntOpen; static vector<char> r,sl,hl,sh,bip; static vector<vector<int>> suc,pred;
  eff.assign(E,-2); if((int)suc.size()<K){suc.resize(K);pred.resize(K);}
  while(true){
    r.assign(K,0); r[cur]=1; q.clear(); q.push_back(cur);
    for(size_t i=0;i<q.size();i++) for(int e:outE[q[i]]) if(c[e]){int t=tgt[e]; if(!r[t]){r[t]=1;q.push_back(t);}}
    static vector<int> live; live.clear();
    for(int e=0;e<E;e++) if(c[e]){int n=0,l=-1; for(int s:src[e]) if(r[s]){n++;l=s;} if(!n) c[e]=0; else {eff[e]= n==1?l:-1; live.push_back(e);}}
    bool ch=false; stampv++; static vector<vector<int>> gs; static vector<pair<int,int>> gp; int ng=0; gp.clear();
    for(int e:live) if(eff[e]>=0){int k=eff[e]*K+tgt[e]; if(pairStamp[k]!=stampv){pairStamp[k]=stampv;pairIdx[k]=ng; if((int)gs.size()<=ng) gs.push_back({}); gs[ng].clear(); gp.push_back({eff[e],tgt[e]}); ng++;} gs[pairIdx[k]].push_back(e);}
    auto tot=[&](vector<int>&v){int s=0;for(int e:v)s+=c[e];return s;};
    auto take=[&](vector<int>&v,int k){for(int e:v){int x=min<int>(k,c[e]);c[e]-=x;k-=x;}};
    for(int g=0;g<ng;g++){int u=gp[g].first,v=gp[g].second; if(u==v){int s=tot(gs[g]); if(s>=2){take(gs[g],s-s%2);ch=true;}}
      else if(u<v){int k=v*K+u; if(pairStamp[k]==stampv){int h=pairIdx[k]; int m=min(tot(gs[g]),tot(gs[h])); if(m){take(gs[g],m);take(gs[h],m);ch=true;}}}}
    if(ch) continue;
    sl.assign(K,0); hl.assign(K,0); for(int v:q){suc[v].clear();pred[v].clear();}
    for(int e:live){int t=tgt[e]; for(int s:src[e]) if(r[s]){ if(s==t){ if(eff[e]>=0) sl[s]=1; else hl[s]=1;} else {suc[s].push_back(t);pred[t].push_back(s);}}}
    lab.assign(K,-1); cntOpen.assign(K,0); for(int v:q) cntOpen[v]=suc[v].size();
    static vector<int> wq; wq.clear(); size_t wh=0;
    auto setl=[&](int v,int x){ if(lab[v]<0){lab[v]=x;wq.push_back(v);} };
    auto prop=[&](){ while(wh<wq.size()){int v=wq[wh++]; for(int p:pred[v]) if(lab[p]<0){ if(lab[v]==0) setl(p,1); else if(--cntOpen[p]==0&&!hl[p]) setl(p,sl[p]); }}};
    for(int v:q) if(cntOpen[v]==0&&!hl[v]) setl(v,sl[v]);
    prop();
    while(lab[cur]<0){
      idx.assign(K,-1); low.assign(K,0); comp.assign(K,-1); st.clear(); int ti=0,nc=0;
      // iterative tarjan
      static vector<pair<int,int>> cs; 
      for(int root:q) if(lab[root]<0&&idx[root]<0){ cs.clear(); cs.push_back({root,0}); idx[root]=low[root]=ti++; st.push_back(root);
        while(!cs.empty()){ int v=cs.back().first; if(cs.back().second<(int)suc[v].size()){ int t=suc[v][cs.back().second++]; if(lab[t]>=0) continue; if(idx[t]<0){idx[t]=low[t]=ti++;st.push_back(t);cs.push_back({t,0});} else if(comp[t]<0) low[v]=min(low[v],idx[t]); }
          else { if(low[v]==idx[v]){int w;do{w=st.back();st.pop_back();comp[w]=nc;}while(w!=v);nc++;} cs.pop_back(); if(!cs.empty()){int p=cs.back().first; low[p]=min(low[p],low[v]);} } } }
      nl.assign(nc,0); bip.assign(nc,1); sh.assign(nc,0); col.assign(K,-1);
      for(int v:q) if(lab[v]<0){ if(sl[v]) nl[comp[v]]++; if(hl[v]) sh[comp[v]]=1;}
      static vector<int> b; for(int v:q) if(lab[v]<0&&col[v]<0){ col[v]=0; b.clear(); b.push_back(v);
        for(size_t i=0;i<b.size();i++) for(int t:suc[b[i]]) if(lab[t]<0&&comp[t]==comp[v]){ if(col[t]<0){col[t]=1-col[b[i]];b.push_back(t);} else if(col[t]==col[b[i]]) bip[comp[v]]=0;}}
      inw.assign(K,0); for(int e:live) if(lab[tgt[e]]<0){bool lv=false,self=false; for(int x:src[e]) if(r[x]&&lab[x]<0){lv=true; if(x==tgt[e]) self=true;} if(lv&&!(self&&eff[e]>=0)) inw[tgt[e]]+=c[e];}
      size_t before=wq.size();
      for(int v:q) if(v!=cur&&lab[v]<0&&sl[v]&&!hl[v]&&inw[v]==1) setl(v,1);
      for(int v:q) if(lab[v]<0&&sl[v]&&!sh[comp[v]]&&bip[comp[v]]&&nl[comp[v]]==1) setl(v,1);
      if(wq.size()==before) break; prop();
    }
    if(lab[cur]>=0) return lab[cur];
    bool ch3=false; for(int e:live) if(lab[tgt[e]]>=0){c[e]=0;ch3=true;}
    if(!ch3) return -1;
  }
}
int skn; int skrec(int cur,V c,int top){ int l=norm(cur,c); if(l>=0) return l; if(++skn>40) return 2;
  vector<pair<int,V>> ch; for(int e:outE[cur]) if(c[e]){ V d=c; d[e]--; int x=norm(tgt[e],d); if(x==0) return 1; if(x<0) ch.push_back({tgt[e],d}); }
  for(auto&x:ch){int v=skrec(x.first,x.second,0); if(v==0) return 1; if(v==2) return 2;} return 0; }
int pred3(int cur,const V&c){ static vector<char> r; static vector<int> q,nl; r.assign(K,0); r[cur]=1; q.assign(1,cur);
  for(size_t i=0;i<q.size();i++) for(int e:outE[q[i]]) if(c[e]&&!r[tgt[e]]){r[tgt[e]]=1;q.push_back(tgt[e]);}
  nl.assign(K,0); for(int e=0;e<E;e++) if(c[e]){int n=0;bool self=false; for(int x:src[e]) if(r[x]){n++; if(x==tgt[e]) self=true;} if(n==1&&self) nl[tgt[e]]+=c[e];}
  if(nl[cur]%2) return 3; V d=c; for(int e=0;e<E;e++) if(d[e]&&nl[tgt[e]]%2) d[e]=0; skn=0; return skrec(cur,d,1); }
const unsigned INF=1000000000;
// ---- reservation plan: is the mover at cur beaten by a fixed table of reserved replies?  c is reduced by norm.
long planTry=0,planOk=0,planSteps=0; int PB=60; double AL=0;
struct Plan{ V const*c; int cur; vector<int> b,Rn,D,mode,need_; vector<int> resv; vector<pair<int,int>> R; vector<char> reach; int steps; vector<vector<pair<int,int>>> mt; vector<char> mtok; vector<int> tmp;
  vector<pair<int,int>>&M(int p){ if(!mtok[p]){ mtok[p]=1; auto&v=mt[p]; v.clear(); for(int e:outE[p]) if((*c)[e]){ int t=tgt[e]; if(tmp[t]<0){tmp[t]=v.size(); v.push_back({t,0});} v[tmp[t]].second+=(*c)[e]; } for(auto&x:v) tmp[x.first]=-1; } return mt[p]; }
  int need(int y){ if(D[y]<=0) return 0; if(mode[y]) return D[y]-1-Rn[y]; return D[y]+b[y]-Rn[y]; } // mode 1: the loop itself is one of the doors once y is open
  void open(int p,int sg){ // b[p]+=1 or undo
    if(sg>0){ b[p]++; for(auto&x:M(p)) if(x.second>=b[p]) D[x.first]++; } else { for(auto&x:M(p)) if(x.second>=b[p]) D[x.first]--; b[p]--; } }
  bool okReply(int y,int e){ if((*c)[e]-resv[e]<=0) return false; for(int s:src[e]) if(s!=y&&b[s]>0) return false; int p=tgt[e]; if(mode[p]) return false;
    if(p==y){ if(b[y]>0||y==cur) return false; for(int s:src[e]) if(s!=y&&reach[s]) return false; int lc=0; for(auto&x:M(y)) if(x.first==y) lc=x.second; if(lc!=1) return false; return true; }
    if(b[p]==0) for(auto&r:R) if(r.second!=p) for(int s:src[r.first]) if(s==p) return false;
    return true; }
  int cost(int y,int e){ int p=tgt[e],k=0; for(auto&x:M(p)) if(x.second>=b[p]+1){ int t=x.first; if(p==y&&t==y) continue; int n0=max(0,need(t)); D[t]++; int n1=max(0,need(t)); D[t]--; k+=n1-n0; } if(D[p]>0&&p!=y) k++; return k; }
  bool dfs(int left){ if(++steps>PB) return false; // choose the needy syllable with fewest usable replies
    int by=-1,bn=1<<30,tot=0; static vector<int> dummy; for(size_t i=0;i<touched.size();i++){ int y=touched[i]; int n=need(y); if(n<=0) continue; tot+=n; int k=0; for(int e:outE[y]) if(okReply(y,e)) k+=(*c)[e]-resv[e]; if(k<n) return false; if(k-n<bn){bn=k-n;by=y;} }
    if(by<0) return true; if(tot>left) return false; int y=by; vector<pair<int,int>> cand; vector<char> ts; for(int e:outE[y]) if(okReply(y,e)){ bool dup=false; for(auto&q:cand) if(tgt[q.second]==tgt[e]&&src[q.second].size()<=src[e].size()) dup=true; if(!dup) cand.push_back({cost(y,e)*64+min<int>(63,M(tgt[e]).size()),e}); }
    sort(cand.begin(),cand.end()); int tried=0;
    for(auto&q:cand){ int e=q.second,p=tgt[e]; if(q.first/64>left) break; size_t t0=touched.size(); bool lp=p==y; resv[e]++; Rn[y]++; R.push_back({e,y}); if(lp) mode[y]=1; open(p,1); for(auto&x:M(p)) if(!in[x.first]){in[x.first]=1;touched.push_back(x.first);} if(!in[p]){in[p]=1;touched.push_back(p);}
      if(dfs(left)) return true;
      while(touched.size()>t0){in[touched.back()]=0;touched.pop_back();} open(p,-1); if(lp) mode[y]=0; R.pop_back(); Rn[y]--; resv[e]--; if(steps>PB) return false; if(q.first/64==0&&!lp) return false; if(++tried>=4) break; }
    return false; }
  vector<int> touched; vector<char> in;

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
  bool run(int cu,const V&cc){ c=&cc; cur=cu; b.assign(K,0);Rn.assign(K,0);D.assign(K,0);mode.assign(K,0);resv.assign(E,0);R.clear();mtok.assign(K,0);mt.resize(K);tmp.assign(K,-1);touched.clear();in.assign(K,0);steps=0;
    reach.assign(K,0); reach[cur]=1; vector<int> q{cur}; for(size_t i=0;i<q.size();i++) for(auto&x:M(q[i])) if(!reach[x.first]){reach[x.first]=1;q.push_back(x.first);}
    open(cur,1); for(auto&x:M(cur)) {in[x.first]=1;touched.push_back(x.first);} bool r=dfs(40); planTry++; planOk+=r; planSteps+=steps; return r; } } PL_;
vector<vector<pair<int,int>>> plans;


struct N{uint32_t pn,dn; uint32_t off; uint16_t k; int16_t cur; bool ex;};
vector<N> T; vector<int32_t> CH; vector<int16_t> CE; // children
vector<pair<uint64_t,int32_t>> HT; uint64_t mask;
int32_t* slot(uint64_t h){ uint64_t i=h&mask; while(HT[i].second>=0&&HT[i].first!=h) i=(i+1)&mask; HT[i].first=h; return &HT[i].second; }
vector<array<uint64_t,16>> Z; vector<uint64_t> ZC;
uint64_t hk(int cur,const V&c){uint64_t h=ZC[cur]; for(int e=0;e<E;e++) if(c[e]) h^=Z[e][min<int>(c[e],15)]; return h;}
long expn=0; double tl; long nl_; clock_t t0; bool stop_=false; int A_=16,LP=80;
vector<char> planFlag; bool isPlan(int i){ return i<(int)planFlag.size()&&planFlag[i]; }
int get(int cur,V&c){ int x=norm(cur,c); if(x==0) return -1; if(x==1) return -2; int32_t*s=slot(hk(cur,c)); if(*s>=0) return *s;
  int p=pred3(cur,c); if(PB>0&&(p==0||p==2)&&PL_.run(cur,c)){ int id=T.size(); T.push_back(N{INF,0,(uint32_t)plans.size(),0,(int16_t)cur,true}); plans.push_back(PL_.R); planFlag.resize(id+1,0); planFlag[id]=1; *s=id; return id; } unsigned a,b; if(p==0){a=A_;b=1; if(AL){ int m=PL_.miss(cur,c); b=1+(unsigned)(AL*m); }} else if(p==1){a=1;b=A_;} else if(p==3){a=1;b=LP;} else {a=3;b=3;}
  int id=T.size(); T.push_back(N{a,b,0,0,(int16_t)cur,false}); *s=id; return id; }
void expand(int i,const V&c0){ T[i].ex=true; expn++; int cur=T[i].cur; static vector<int> ch; static vector<int16_t> ce; ch.clear(); ce.clear();
  for(int e:outE[cur]) if(c0[e]){ V d=c0; d[e]--; int x=get(tgt[e],d); if(x==-1){T[i].pn=0;T[i].dn=INF; T[i].off=CH.size(); T[i].k=1; CH.push_back(-1); CE.push_back(e); return;} if(x>=0){ch.push_back(x);ce.push_back(e);} }
  T[i].off=CH.size(); T[i].k=ch.size(); CH.insert(CH.end(),ch.begin(),ch.end()); CE.insert(CE.end(),ce.begin(),ce.end()); if(ch.empty()){T[i].pn=INF;T[i].dn=0;} }
void mid(int i,unsigned tp,unsigned td,const V&c){
  if(!T[i].ex){ expand(i,c); if((clock()-t0)/(double)CLOCKS_PER_SEC>tl||(long)T.size()>nl_) stop_=true; }
  while(!stop_){ N&n=T[i]; if(n.pn==0||n.dn==0) return; unsigned p1=INF,p2=INF,mx=0; int best=-1,k=0; bool lost=true;
    for(int q=0;q<n.k;q++){ N&d=T[CH[n.off+q]]; if(d.dn==0){n.pn=0;n.dn=INF;return;} if(d.pn==0) continue; lost=false; k++; mx=max(mx,d.pn); if(best<0||d.dn<p1||(d.dn==p1&&d.pn<T[CH[n.off+best]].pn)){p2=p1;p1=d.dn;best=q;} else p2=min(p2,d.dn); }
    if(lost){n.pn=INF;n.dn=0;return;}
    n.pn=p1; n.dn=min<unsigned>(INF-1,mx+(k-1)); if(n.pn>=tp||n.dn>=td) return;
    unsigned ctd=min<unsigned>(tp,(unsigned)(p2>=INF?INF-1:p2+1+p2/4)), ctp= td>=INF-1?INF-1: td-(k-1);
    int b=CH[n.off+best]; V d=c; d[CE[n.off+best]]--; int x=norm(T[b].cur,d); if(x!=-1){fprintf(stderr,"inconsistent\n");exit(3);}
    mid(b,max(ctp,T[b].pn+1),max(ctd,T[b].dn+1),d); } }
int main(int a,char**b){ tl=atof(b[1]); nl_=atol(b[2]); if(a>3)A_=atoi(b[3]); if(a>4)LP=atoi(b[4]); if(a>6)PB=atoi(b[6]); if(a>7)AL=atof(b[7]); int cur; if(scanf("%d %d %d",&K,&E,&cur)!=3) return 1; src.resize(E);tgt.resize(E);V c(E); outE.resize(K);
  for(int e=0;e<E;e++){int n; if(scanf("%d",&n)!=1) return 1; src[e].resize(n); for(int&s:src[e]){ if(scanf("%d",&s)!=1) return 1; outE[s].push_back(e);} int k; if(scanf("%d %d",&tgt[e],&k)!=2) return 1; c[e]=k;}
  Z.resize(E); for(auto&z:Z) for(auto&x:z) x=rg(); for(int i=0;i<K;i++) ZC.push_back(rg()); pairIdx.assign(K*K,0); pairStamp.assign(K*K,0);
  uint64_t sz=1; while(sz<(uint64_t)nl_*3/2+4096) sz*=2; HT.assign(sz,{0,-1}); mask=sz-1; T.reserve(nl_+4096); t0=clock();
  int r=get(cur,c); if(r<0){printf("%s static\n",r==-1?"L":"W");return 0;}
  double lastp=0; while(!stop_&&T[r].pn&&T[r].dn) mid(r,INF-1,INF-1,c);
  printf("%s pn=%u dn=%u expanded=%ld nodes=%zu sec=%.1f",T[r].pn==0?"W":T[r].dn==0?"L":"?",T[r].pn,T[r].dn,expn,T.size(),(clock()-t0)/(double)CLOCKS_PER_SEC);
  printf(" plan %ld/%ld steps %.1f",planOk,planTry,planSteps/(double)max(1L,planTry)); if(a>5&&(T[r].pn==0||T[r].dn==0)){ FILE*f=fopen(b[5],"w"); vector<char> seen(T.size(),0); vector<int> st{r}; seen[r]=1; fprintf(f,"%d\n",r); long cnt=0;
    while(!st.empty()){ int i=st.back(); st.pop_back(); N&n=T[i]; cnt++; int*ch=&CH[n.off]; short*ce=&CE[n.off]; if(n.pn==0){ int j=0; while(!(ch[j]<0||T[ch[j]].dn==0)) j++; fprintf(f,"%d W %d %d\n",i,(int)ce[j],ch[j]); if(ch[j]>=0&&!seen[ch[j]]){seen[ch[j]]=1;st.push_back(ch[j]);} }
      else if(n.k==0&&n.pn==INF&&n.off<plans.size()&&isPlan(i)){ fprintf(f,"%d P %d",i,(int)plans[n.off].size()); for(auto&x:plans[n.off]) fprintf(f," %d %d",x.first,x.second); fputs("\n",f); } else { fprintf(f,"%d L %d",i,(int)n.k); for(int j=0;j<n.k;j++){ fprintf(f," %d %d",(int)ce[j],ch[j]); if(!seen[ch[j]]){seen[ch[j]]=1;st.push_back(ch[j]);} } fputs("\n",f);} }
    fclose(f); printf(" proof=%ld",cnt); }
  if(T[r].pn&&T[r].dn){ printf(" | children:"); for(int j=0;j<T[r].k;j++){N&d=T[CH[T[r].off+j]]; printf(" %d:%u/%u",CE[T[r].off+j],d.pn,d.dn);} } puts(""); }
