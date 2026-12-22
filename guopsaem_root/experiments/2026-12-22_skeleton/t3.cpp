// own solver with reductions; flag bit0: T1 rule (odd loop + bipartite SCC => W). prints value,nodes
// input (stdin): many positions: "K E cur" then E lines: ns s.. t count. Node cap argv[2].
#include <bits/stdc++.h>
using namespace std; typedef vector<unsigned char> V;
int K,E; vector<vector<int>> src; vector<int> tgt; int flag; long cap,nodes; bool capped;
unordered_map<string,char> memo;
// normalize: returns label of cur (0 L,1 W,-1) and core counts
int norm(int cur,V&c,vector<int>*labout=nullptr){
  vector<int> lab(K,-1);
  while(true){
    // reachability through unknown vertices with unknown targets
    vector<char> r(K,0); r[cur]=1; vector<int> q{cur}; vector<vector<int>> ex(K);
    // effective single source: compute reach fixpoint
    vector<vector<int>> os(K); for(int e=0;e<E;e++) if(c[e]) for(int s:src[e]) os[s].push_back(e);
    for(size_t i=0;i<q.size();i++) for(int e:os[q[i]]){int t=tgt[e]; if(!r[t]){r[t]=1;q.push_back(t);}}
    vector<int> eff(E,-2); // -2 dead, -1 shared, >=0 single source
    for(int e=0;e<E;e++) if(c[e]){int n=0,l=-1; for(int s:src[e]) if(r[s]){n++;l=s;} if(!n) c[e]=0; else eff[e]= n==1?l:-1;}
    // merge identical + cancel
    map<pair<int,int>,vector<int>> g; for(int e=0;e<E;e++) if(c[e]&&eff[e]>=0) g[{eff[e],tgt[e]}].push_back(e);
    bool ch=false;
    auto tot=[&](vector<int>&v){int s=0;for(int e:v)s+=c[e];return s;};
    auto take=[&](vector<int>&v,int k){for(int e:v){int x=min<int>(k,c[e]);c[e]-=x;k-=x;}};
    for(auto&p:g){int u=p.first.first,v=p.first.second; if(u==v){int s=tot(p.second); if(s>=2){take(p.second,s-s%2);ch=true;}}
      else if(u<v){auto it=g.find({v,u}); if(it!=g.end()){int m=min(tot(p.second),tot(it->second)); if(m){take(p.second,m);take(it->second,m);ch=true;}}}}
    if(ch) continue;
    // static labels
    vector<char> sl(K,0),hl(K,0); vector<vector<int>> suc(K);
    for(int e=0;e<E;e++) if(c[e]) for(int s:src[e]) if(r[s]){ if(s==tgt[e]){ if(eff[e]>=0) sl[s]=1; else hl[s]=1;} else suc[s].push_back(tgt[e]);}
    fill(lab.begin(),lab.end(),-1);
    while(true){
      bool c2=true; while(c2){c2=false; for(int v:q) if(lab[v]<0){bool all=true,has=false; for(int t:suc[v]){if(lab[t]==0)has=true; if(lab[t]!=1)all=false;}
        if(has){lab[v]=1;c2=true;} else if(all&&!hl[v]){lab[v]=sl[v];c2=true;}}}
      if(!(flag&3)) break;
      // T1: SCC of unlabeled graph, bipartite check with other loops
      vector<int> idx(K,-1),low(K),comp(K,-1),st; int ti=0,nc=0; 
      function<void(int)> dfs=[&](int v){idx[v]=low[v]=ti++;st.push_back(v); for(int t:suc[v]) if(lab[t]<0){ if(idx[t]<0){dfs(t);low[v]=min(low[v],low[t]);} else if(comp[t]<0) low[v]=min(low[v],idx[t]);}
        if(low[v]==idx[v]){int w;do{w=st.back();st.pop_back();comp[w]=nc;}while(w!=v);nc++;}};
      for(int v:q) if(lab[v]<0&&idx[v]<0) dfs(v);
      vector<int> nl(nc,0); vector<char> bip(nc,1); vector<int> col(K,-1); vector<char> sh(nc,0);
      for(int v:q) if(lab[v]<0){ if(sl[v]) nl[comp[v]]++; if(hl[v]) sh[comp[v]]=1;}
      for(int v:q) if(lab[v]<0&&col[v]<0){ col[v]=0; vector<int> b{v}; vector<vector<int>>*dummy=nullptr;(void)dummy;
        // directed BFS inside SCC suffices (strongly connected)
        for(size_t i=0;i<b.size();i++) for(int t:suc[b[i]]) if(lab[t]<0&&comp[t]==comp[v]){ if(col[t]<0){col[t]=1-col[b[i]];b.push_back(t);} else if(col[t]==col[b[i]]) bip[comp[v]]=0;}}
      vector<int> inw(K,0); if(flag&2) for(int e=0;e<E;e++) if(c[e]&&lab[tgt[e]]<0){bool lv=false,self=false; for(int x:src[e]) if(r[x]&&lab[x]<0){lv=true; if(x==tgt[e]) self=true;} if(lv&&!(self&&eff[e]>=0)) inw[tgt[e]]+=c[e];}
      bool any=false; if(flag&2) for(int v:q) if(v!=cur&&lab[v]<0&&sl[v]&&!hl[v]&&inw[v]==1){lab[v]=1;any=true;}
      if(flag&1) for(int v:q) if(lab[v]<0&&sl[v]&&!sh[comp[v]]&&bip[comp[v]]&&nl[comp[v]]==1){lab[v]=1;any=true;}
      if(!any) break;
    }
    if(labout)*labout=lab;
    if(lab[cur]>=0) return lab[cur];
    bool ch3=false; for(int e=0;e<E;e++) if(c[e]&&lab[tgt[e]]>=0){c[e]=0;ch3=true;} // unlabeled sources only have W targets; labelled sources unreachable then
    if(!ch3) return -1;
  }
}
int sknodes; unordered_map<string,char> skm;
int skrec(int cur,V c){ // loop-free game: moves into looped syllables already removed
  int l=norm(cur,c); if(l>=0) return l; if(++sknodes>60) return 2;
  vector<tuple<int,int,V>> ch;
  for(int e=0;e<E;e++) if(c[e]&&find(src[e].begin(),src[e].end(),cur)!=src[e].end()){ V d=c; d[e]--; V d0=d; int x=norm(tgt[e],d); if(x==0) return 1; if(x<0) ch.push_back({0,e,d}); }
  bool unk=false; for(auto&x:ch){int v=skrec(tgt[get<1>(x)],get<2>(x)); if(v==0) return 1; if(v==2) return 2;}
  return 0; }
int pred(int cur,const V&c){ // 0 predicted L, 1 predicted W, 2 unknown, 3 own loop
  vector<char> r(K,0); r[cur]=1; vector<int> q{cur}; vector<vector<int>> os(K); for(int e=0;e<E;e++) if(c[e]) for(int x:src[e]) os[x].push_back(e);
  for(size_t i=0;i<q.size();i++) for(int e:os[q[i]]) if(!r[tgt[e]]){r[tgt[e]]=1;q.push_back(tgt[e]);}
  vector<int> nl(K,0); for(int e=0;e<E;e++) if(c[e]){int n=0;bool self=false; for(int x:src[e]) if(r[x]){n++; if(x==tgt[e]) self=true;} if(n==1&&self) nl[tgt[e]]+=c[e];}
  if(nl[cur]%2) return 3; V d=c; for(int e=0;e<E;e++) if(d[e]&&nl[tgt[e]]%2) d[e]=0; sknodes=0; return skrec(cur,d); }
int solve(int cur,V c){
  int l=norm(cur,c); if(l>=0) return l;
  string k((char*)c.data(),c.size()); k.push_back(cur); auto it=memo.find(k); if(it!=memo.end()) return it->second;
  if(++nodes>cap){capped=true;return 0;}
  // moves
  vector<pair<int,int>> mv; for(int e=0;e<E;e++) if(c[e]&&find(src[e].begin(),src[e].end(),cur)!=src[e].end()) mv.push_back({0,e});
  vector<pair<int,int>> later; set<int> seen;
  vector<tuple<int,int,V>> ch;
  for(auto&m:mv){int t=tgt[m.second]; V d=c; d[m.second]--; int x=norm(t,d); if(x==0){memo[k]=1;return 1;} if(x<0){int s=0;for(auto y:d)s+=y; static const int rk[4]={0,2,1,3}; ch.push_back({rk[pred(t,d)]*1000000+s,m.second,d});}}
  sort(ch.begin(),ch.end(),[](auto&a,auto&b){return get<0>(a)<get<0>(b);});
  for(auto&x:ch){int v=solve(tgt[get<1>(x)],get<2>(x)); if(capped) return 0; if(v==0){memo[k]=1;return 1;}}
  memo[k]=0; return 0;
}
int RM=1,TR=-1; unordered_map<string,char> rm_[2]; long rn=0;
// rsolve(cur,c,y): y=1 if restricted player Y to move. returns 1 if mover wins under restriction
int rsolve(int cur,V c,int y){
  int l=norm(cur,c); if(l>=0) return l;
  string k((char*)c.data(),c.size()); k.push_back(cur); auto it=rm_[y].find(k); if(it!=rm_[y].end()) return it->second;
  if(++rn>cap){capped=true;return 0;}
  vector<int> toT(K,0); for(int e=0;e<E;e++) if(c[e]&&tgt[e]==TR) for(int s:src[e]) toT[s]=1;
  vector<tuple<int,int,V>> ch; bool must=y&&toT[cur]&&cur!=TR;
  for(int e=0;e<E;e++) if(c[e]&&find(src[e].begin(),src[e].end(),cur)!=src[e].end()){ int t=tgt[e];
    if(must&&t!=TR) continue; if(RM==1&&y&&!must&&(t==TR||toT[t])&&t!=cur) continue;
    V d=c;d[e]--; int x=norm(t,d); if(x==0){rm_[y][k]=1;return 1;} if(x<0){int s=0;for(auto q:d)s+=q; ch.push_back({s,e,d});}}
  sort(ch.begin(),ch.end(),[](auto&a,auto&b){return get<0>(a)<get<0>(b);});
  for(auto&x:ch){int v=rsolve(tgt[get<1>(x)],get<2>(x),!y); if(capped) return 0; if(v==0){rm_[y][k]=1;return 1;}}
  rm_[y][k]=0; return 0;
}
int main(int a,char**b){ int restr= a>3?atoi(b[3]):0; RM=restr; flag=atoi(b[1]); cap=atol(b[2]); int cur;
  while(scanf("%d %d %d",&K,&E,&cur)==3){ src.assign(E,{});tgt.assign(E,0);V c(E); for(int e=0;e<E;e++){int n;scanf("%d",&n);src[e].resize(n);for(int&s:src[e])scanf("%d",&s);int t,k;scanf("%d %d",&t,&k);tgt[e]=t;c[e]=k;}
    memo.clear();nodes=0;capped=false; V d=c; vector<int> lab(K,-1); int l=norm(cur,d,&lab); int left=0; for(auto x:d)left+=x; if(l>=0)left=0;
    if(restr){TR=cur;rn=0;rm_[0].clear();rm_[1].clear();capped=false;int v=rsolve(cur,c,0);printf("restricted %s %ld\n",capped?"?":v?"notproved":"L",rn);fflush(stdout);continue;}
    int v=solve(cur,c); printf("%s %ld static=%d core=%d\n",capped?"?":v?"W":"L",nodes,l,left); fflush(stdout);} }
