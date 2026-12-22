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
struct P{ unique_ptr<uint64_t[]> b; vector<pair<int,int>> x; };
struct N{unsigned pn,dn; short cur; bool ex; P c; vector<int> ch; vector<short> ce;};
P pack(const V&c){ P p; p.b.reset(new uint64_t[(E+63)/64]()); for(int e=0;e<E;e++) if(c[e]){p.b[e>>6]|=1ull<<(e&63); if(c[e]>1)p.x.push_back({e,c[e]});} return p;}
V unpack(const P&p){ V c(E); for(int e=0;e<E;e++) c[e]=p.b[e>>6]>>(e&63)&1; for(auto&y:p.x)c[y.first]=y.second; return c;} // pn: mover wins, dn: mover loses
deque<N> T; struct HH{size_t operator()(const H&h)const{return (size_t)h;}}; unordered_map<H,int,HH> M;
H hk(int cur,const V&c){H h=zc[cur]; for(int e=0;e<E;e++) if(c[e]) h+=zob[e][min<int>(c[e],63)]; return h;}
long expn=0; double tl; long nl_; clock_t t0; bool stop_=false; int A_=8,LP=40;
int get(int cur,V&c){ int x=norm(cur,c); if(x==0) return -1; if(x==1) return -2; H h=hk(cur,c); auto it=M.find(h); if(it!=M.end()) return it->second;
  int p=pred3(cur,c); unsigned a,b; if(p==0){a=A_;b=1;} else if(p==1){a=1;b=A_;} else if(p==3){a=1;b=LP;} else {a=3;b=3;}
  int id=T.size(); T.push_back(N{a,b,(short)cur,false,pack(c),{},{}}); M.emplace(h,id); return id; }
void expand(int i){ T[i].ex=true; expn++; V c=unpack(T[i].c); int cur=T[i].cur; vector<int> ch; vector<short> ce; for(int e:outE[cur]) if(c[e]){ V d=c; d[e]--; int x=get(tgt[e],d); if(x==-1){T[i].pn=0;T[i].dn=INF; T[i].ce={(short)e}; T[i].ch={-1}; T[i].c=P(); return;} if(x>=0){ch.push_back(x);ce.push_back((short)e);} } ch.shrink_to_fit(); ce.shrink_to_fit();
  T[i].ch=ch;T[i].ce=ce; if(ch.empty()){T[i].pn=INF;T[i].dn=0;} T[i].c=P(); }
void mid(int i,unsigned tp,unsigned td){
  if(!T[i].ex){ expand(i); if((clock()-t0)/(double)CLOCKS_PER_SEC>tl||(long)T.size()>nl_) stop_=true; }
  while(!stop_){ N&n=T[i]; if(n.pn==0||n.dn==0) return; unsigned p1=INF,p2=INF,mx=0; int best=-1,k=0; bool lost=true; 
    for(int j:n.ch){ N&d=T[j]; if(d.dn==0){n.pn=0;n.dn=INF;return;} if(d.pn==0) continue; lost=false; k++; mx=max(mx,d.pn); if(best<0||d.dn<p1||(d.dn==p1&&d.pn<T[best].pn)){p2=p1;p1=d.dn;best=j;} else p2=min(p2,d.dn); }
    if(lost){n.pn=INF;n.dn=0;return;}
    n.pn=p1; n.dn=min<unsigned>(INF-1,mx+(k-1)); if(n.pn>=tp||n.dn>=td) return;
    unsigned ctd=min<unsigned>(tp,(unsigned)(p2>=INF?INF-1:p2+1+p2/4)); // child's dn limit
    unsigned ctp= td>=INF-1?INF-1: td-(k-1); // child's pn limit
    mid(best,max(ctp,T[best].pn+1),max(ctd,T[best].dn+1)); } }
int main(int a,char**b){ tl=atof(b[1]); nl_=atol(b[2]); if(a>3)A_=atoi(b[3]); if(a>4)LP=atoi(b[4]); int cur; if(scanf("%d %d %d",&K,&E,&cur)!=3) return 1; src.resize(E);tgt.resize(E);V c(E); outE.resize(K);
  for(int e=0;e<E;e++){int n; if(scanf("%d",&n)!=1) return 1; src[e].resize(n); for(int&s:src[e]){ if(scanf("%d",&s)!=1) return 1; outE[s].push_back(e);} int k; if(scanf("%d %d",&tgt[e],&k)!=2) return 1; c[e]=k;}
  zob.resize(E); for(auto&z:zob) for(auto&x:z) x=((H)rg()<<64)|rg(); for(int i=0;i<K;i++) zc.push_back(((H)rg()<<64)|rg()); pairIdx.assign(K*K,0); pairStamp.assign(K*K,0); t0=clock();
  int r=get(cur,c); if(r<0){printf("%s static\n",r==-1?"L":"W");return 0;} 
  while(!stop_&&T[r].pn&&T[r].dn) mid(r,INF-1,INF-1);
  printf("%s pn=%u dn=%u expanded=%ld nodes=%zu sec=%.1f",T[r].pn==0?"W":T[r].dn==0?"L":"?",T[r].pn,T[r].dn,expn,T.size(),(clock()-t0)/(double)CLOCKS_PER_SEC);
  if(a>5&&(T[r].pn==0||T[r].dn==0)){ // proof: lines "id W edge child" (child -1: static loss) or "id L k edge child ..." (static wins for the receiver are left out)
    FILE*f=fopen(b[5],"w"); vector<char> seen(T.size(),0); vector<int> st{r}; seen[r]=1; fprintf(f,"%d\n",r); long cnt=0;
    while(!st.empty()){ int i=st.back(); st.pop_back(); N&n=T[i]; cnt++; if(n.pn==0){ int j=0; while(!(n.ch[j]<0||T[n.ch[j]].dn==0)) j++; fprintf(f,"%d W %d %d\n",i,(int)n.ce[j],n.ch[j]); if(n.ch[j]>=0&&!seen[n.ch[j]]){seen[n.ch[j]]=1;st.push_back(n.ch[j]);} }
      else { fprintf(f,"%d L %zu",i,n.ch.size()); for(size_t j=0;j<n.ch.size();j++){ fprintf(f," %d %d",(int)n.ce[j],n.ch[j]); if(!seen[n.ch[j]]){seen[n.ch[j]]=1;st.push_back(n.ch[j]);} } fputs("\n",f);} }
    fclose(f); printf(" proof=%ld",cnt); }
  if(T[r].pn&&T[r].dn){ printf(" | children:"); for(size_t j=0;j<T[r].ch.size();j++){N&d=T[T[r].ch[j]]; printf(" %d:%u/%u",T[r].ce[j],d.pn,d.dn);} } puts(""); }
