s=open('t8.cpp').read()
plan=r'''
// ---- reservation plan: is the mover at cur beaten by a fixed table of reserved replies?  c is reduced by norm.
long planTry=0,planOk=0,planSteps=0; int PB=60;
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
  bool run(int cu,const V&cc){ c=&cc; cur=cu; b.assign(K,0);Rn.assign(K,0);D.assign(K,0);mode.assign(K,0);resv.assign(E,0);R.clear();mtok.assign(K,0);mt.resize(K);tmp.assign(K,-1);touched.clear();in.assign(K,0);steps=0;
    reach.assign(K,0); reach[cur]=1; vector<int> q{cur}; for(size_t i=0;i<q.size();i++) for(auto&x:M(q[i])) if(!reach[x.first]){reach[x.first]=1;q.push_back(x.first);}
    open(cur,1); for(auto&x:M(cur)) {in[x.first]=1;touched.push_back(x.first);} bool r=dfs(40); planTry++; planOk+=r; planSteps+=steps; return r; } } PL_;
vector<vector<pair<int,int>>> plans;
'''
a="const unsigned INF=1000000000;"; assert s.count(a)==1; s=s.replace(a,a+plan)
a="  int p=pred3(cur,c); unsigned a,b;"; assert s.count(a)==1
s=s.replace(a,"  int p=pred3(cur,c); if(PB>0&&(p==0||p==2)&&PL_.run(cur,c)){ int id=T.size(); T.push_back(N{INF,0,(uint32_t)plans.size(),0,(int16_t)cur,true}); plans.push_back(PL_.R); *s=id; return id; } unsigned a,b;")
s=s.replace("if(a>4)LP=atoi(b[4]);","if(a>4)LP=atoi(b[4]); if(a>6)PB=atoi(b[6]);")
s=s.replace('else { fprintf(f,"%d L %d",i,(int)n.k);','else if(n.k==0&&n.pn==INF&&n.off<plans.size()&&isPlan(i)){ fprintf(f,"%d P %d",i,(int)plans[n.off].size()); for(auto&x:plans[n.off]) fprintf(f," %d %d",x.first,x.second); fputs("\\n",f); } else { fprintf(f,"%d L %d",i,(int)n.k);')
s=s.replace("int get(int cur,V&c){","vector<char> planFlag; bool isPlan(int i){ return i<(int)planFlag.size()&&planFlag[i]; }\nint get(int cur,V&c){",1)
s=s.replace("plans.push_back(PL_.R); *s=id;","plans.push_back(PL_.R); planFlag.resize(id+1,0); planFlag[id]=1; *s=id;")
s=s.replace('if(a>5&&(T[r].pn==0','printf(" plan %ld/%ld steps %.1f",planOk,planTry,planSteps/(double)max(1L,planTry)); if(a>5&&(T[r].pn==0')
open('t9.cpp','w').write(s)
