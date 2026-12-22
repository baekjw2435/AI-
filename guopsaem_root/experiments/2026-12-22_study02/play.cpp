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
int SKCAP=3000; int skn; int skrec(int cur,V c,int top){ int l=norm(cur,c); if(l>=0) return l; if(++skn>SKCAP) return 2;
  vector<pair<int,V>> ch; for(int e:outE[cur]) if(c[e]){ V d=c; d[e]--; int x=norm(tgt[e],d); if(x==0) return 1; if(x<0) ch.push_back({tgt[e],d}); }
  for(auto&x:ch){int v=skrec(x.first,x.second,0); if(v==0) return 1; if(v==2) return 2;} return 0; }
int pred3(int cur,const V&c){ static vector<char> r; static vector<int> q,nl; r.assign(K,0); r[cur]=1; q.assign(1,cur);
  for(size_t i=0;i<q.size();i++) for(int e:outE[q[i]]) if(c[e]&&!r[tgt[e]]){r[tgt[e]]=1;q.push_back(tgt[e]);}
  nl.assign(K,0); for(int e=0;e<E;e++) if(c[e]){int n=0;bool self=false; for(int x:src[e]) if(r[x]){n++; if(x==tgt[e]) self=true;} if(n==1&&self) nl[tgt[e]]+=c[e];}
  if(nl[cur]%2) return 3; V d=c; for(int e=0;e<E;e++) if(d[e]&&nl[tgt[e]]%2) d[e]=0; skn=0; return skrec(cur,d,1); }
const unsigned INF=1000000000;

struct N{uint32_t pn,dn; uint32_t off; uint16_t k; int16_t cur; bool ex;};
vector<N> T; vector<int32_t> CH; vector<int16_t> CE; // children
vector<pair<uint64_t,int32_t>> HT; uint64_t mask;
int32_t* slot(uint64_t h){ uint64_t i=h&mask; while(HT[i].second>=0&&HT[i].first!=h) i=(i+1)&mask; HT[i].first=h; return &HT[i].second; }
vector<array<uint64_t,16>> Z; vector<uint64_t> ZC;
uint64_t hk(int cur,const V&c){uint64_t h=ZC[cur]; for(int e=0;e<E;e++) if(c[e]) h^=Z[e][min<int>(c[e],15)]; return h;}
long expn=0; double tl; long nl_; clock_t t0; bool stop_=false; int A_=16,LP=80;
int get(int cur,V&c){ int x=norm(cur,c); if(x==0) return -1; if(x==1) return -2; int32_t*s=slot(hk(cur,c)); if(*s>=0) return *s;
  int p=pred3(cur,c); unsigned a,b; if(p==0){a=A_;b=1;} else if(p==1){a=1;b=A_;} else if(p==3){a=1;b=LP;} else {a=3;b=3;}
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

// play from the given position: the predicted loser (A) tries everything in a chosen style, the predicted winner (B) follows the skeleton.
bool live(int cur,const V&c){ return pred3(cur,c)==3; }
// B's skeleton-winning words at an open position
vector<int> good(int cur,const V&c,int&unk){ vector<int> g; for(int e:outE[cur]) if(c[e]){ V d=c; d[e]--; int x=norm(tgt[e],d); if(x==0){g.push_back(e);continue;} if(x<0){int p=pred3(tgt[e],d); if(p==0) g.push_back(e); else if(p==2) unk++;} } return g; }
int main(int a,char**b){ long games=atol(b[1]); int style=atoi(b[2]); mt19937_64 r(atoi(b[3])); double tl_=atof(b[4]); int cur; if(scanf("%d %d %d",&K,&E,&cur)!=3) return 1; src.resize(E);tgt.resize(E);V c(E); outE.resize(K);
  for(int e=0;e<E;e++){int n; if(scanf("%d",&n)!=1) return 1; src[e].resize(n); for(int&s:src[e]){ if(scanf("%d",&s)!=1) return 1; outE[s].push_back(e);} int k; if(scanf("%d %d",&tgt[e],&k)!=2) return 1; c[e]=k;}
  pairIdx.assign(K*K,0); pairStamp.assign(K*K,0); V c0=c; int x0=norm(cur,c0); printf("start %d pred %d\n",x0,x0<0?pred3(cur,c0):-9);
  if(style==9){ int u=0; for(int e:good(cur,c0,u)) printf(" %d",e); printf(" unk%d\n",u); return 0; }
  long Bwin=0,fail=0,failfree=0,rec=0,recfree=0,unkn=0,aw=0; double len=0; map<int,long> hist; vector<long> at(400,0),fl(400,0); long g; clock_t t=clock();
  for(g=0;g<games&&(clock()-t)/(double)CLOCKS_PER_SEC<tl_;g++){ int v=cur; V p=c0; int ply=0; bool done=false;
    while(!done){ // A to move, position open and predicted loss
      vector<pair<int,V>> o; vector<int> oe; for(int e:outE[v]) if(p[e]){ V d=p; d[e]--; int x=norm(tgt[e],d); if(x==0){aw++;done=true;break;} if(x<0){o.push_back({tgt[e],d});oe.push_back(e);} }
      if(done) break; if(o.empty()){Bwin++;break;}
      int k; if(style==0) k=r()%o.size(); else { // style 1: leave B as few skeleton replies as possible (sample up to 8 moves)
        k=-1; size_t bg=1e9; vector<int> idx(o.size()); iota(idx.begin(),idx.end(),0); shuffle(idx.begin(),idx.end(),r); for(size_t q=0;q<idx.size()&&q<8;q++){int u=0; size_t n=good(o[idx[q]].first,o[idx[q]].second,u).size(); if(n<bg){bg=n;k=idx[q];} } }
      v=o[k].first; p=o[k].second; ply++; bool lp=live(v,p); int u=0; vector<int> G=good(v,p,u); if(lp){rec++;at[min(ply,399)]++;hist[min<int>(G.size(),9)]++;} else recfree++;
      if(G.empty()){ if(u) unkn++; else if(lp){fail++;fl[min(ply,399)]++;} else failfree++; break; }
      int e=G[r()%G.size()]; V d=p; d[e]--; int x=norm(tgt[e],d); ply++; if(x==0){Bwin++;break;} v=tgt[e]; p=d; }
    len+=ply; }
  printf("games %ld | B wins %ld | stopped: condition fails at a live loop %ld, no reply at loop-free %ld, undecided skeleton %ld, A wins %ld | mean length %.1f\n",g,Bwin,fail,failfree,unkn,aw,len/g);
  printf("loop receptions by B %ld, failing share %.4f%% | number of skeleton replies there:",rec,100.0*fail/max(1L,rec)); for(auto&h:hist) printf(" %d:%ld",h.first,h.second); puts("");
  printf("failures by ply (20 at a time):"); for(int i=0;i<200;i+=20){long x=0,y=0; for(int j=i;j<i+20;j++){x+=at[j];y+=fl[j];} printf(" [%d] %ld/%ld",i,y,x);} puts(""); }
