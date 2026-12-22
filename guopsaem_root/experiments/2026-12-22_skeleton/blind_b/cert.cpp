// depth-limited AND/OR search with certificates (K must be unused, D must be used)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
int nS,nW,root; vector<string> sn,wn; vector<vector<int>> mv; vector<int> to;
struct C{vector<int>K,D;int d;};
vector<vector<C>> Wc,Lc; vector<char> U; u64 H=0; vector<u64> zw,zs; unordered_map<u64,int> fail; 
long long nodes=0; double tl; clock_t t0; bool stop_=false; vector<int> cntU;
static bool ok(const C&c){for(int k:c.K)if(U[k])return false;for(int d:c.D)if(!U[d])return false;return true;}
static void norm(vector<int>&v){sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());}
static void add(vector<C>&L,const C&c){ L.push_back(c); if(L.size()>400) L.erase(L.begin()+100);}
int solve(int s,int d,C&out){ // 1 W, -1 L, 0 unknown within d
  for(auto it=Wc[s].rbegin();it!=Wc[s].rend();++it)if(ok(*it)){out=*it;return 1;}
  for(auto it=Lc[s].rbegin();it!=Lc[s].rend();++it)if(ok(*it)){out=*it;return -1;}
  nodes++; if((nodes&1023)==0&&double(clock()-t0)/CLOCKS_PER_SEC>tl)stop_=true; if(stop_)return 0;
  vector<int> m; for(int w:mv[s]) if(!U[w]) m.push_back(w);
  if(m.empty()){C c;c.D=mv[s];norm(c.D);c.d=0;add(Lc[s],c);out=c;return -1;}
  if(d<=0)return 0;
  u64 key=H^zs[s]; auto f=fail.find(key); if(f!=fail.end()&&f->second>=d)return 0;
  // order children by mobility
  vector<pair<int,int>> o; for(int w:m){int y=to[w],c=0;for(int x:mv[y])c+=!U[x];o.push_back({c,w});}
  sort(o.begin(),o.end());
  bool all=true; C acc; acc.d=0; 
  // first a pass with certificates only happens naturally through solve(d-1)
  for(auto&p:o){int w=p.second;C c;U[w]=1;H^=zw[w];int r=solve(to[w],d-1,c);U[w]=0;H^=zw[w]; if(stop_)return 0;
    if(r==-1){C e;e.K=c.K;e.K.push_back(w);norm(e.K);for(int x:c.D)if(x!=w)e.D.push_back(x);e.d=c.d+1;add(Wc[s],e);out=e;return 1;}
    if(r==0){all=false;}
    else if(all){acc.K.insert(acc.K.end(),c.K.begin(),c.K.end());for(int x:c.D)if(x!=w)acc.D.push_back(x);acc.d=max(acc.d,c.d+1);}
  }
  if(all){for(int w:mv[s])if(U[w])acc.D.push_back(w);norm(acc.K);norm(acc.D);add(Lc[s],acc);out=acc;return -1;}
  fail[key]=d; return 0;
}
void show(const C&c){printf(" K(%zu)={",c.K.size());int n=0;for(int k:c.K)if(n++<60)printf("%s ",wn[k].c_str());printf("} D={");for(int k:c.D)printf("%s ",wn[k].c_str());printf("} depth %d\n",c.d);}
int main(int a,char**v){ tl=atof(v[1]); int maxd=atoi(v[2]); ifstream f("enc.txt"); f>>nS>>nW>>root; mv.resize(nS);sn.resize(nS);
 for(int i=0;i<nS;i++){int k;f>>sn[i]>>k;mv[i].resize(k);for(int&x:mv[i])f>>x;} wn.resize(nW);to.resize(nW);for(int i=0;i<nW;i++)f>>wn[i]>>to[i];
 mt19937_64 r(1);zw.resize(nW);zs.resize(nS);for(auto&x:zw)x=r();for(auto&x:zs)x=r();U.assign(nW,0);Wc.resize(nS);Lc.resize(nS);t0=clock();
 map<string,int> S;for(int i=0;i<nS;i++)S[sn[i]]=i; map<string,int> WI;for(int i=0;i<nW;i++)WI[wn[i]]=i;
 vector<int> dec(nW,0);
 for(int d=1;d<=maxd&&!stop_;d++){ 
   // all syllables from the empty state
   int nw=0,nl=0; if(a>3) for(int s=0;s<nS;s++){C c;int x=solve(s,d,c);nw+=x==1;nl+=x==-1; if(stop_)break;}
   for(int w:mv[root]) if(!dec[w]){C c;U[w]=1;H^=zw[w];int x=solve(to[w],d,c);U[w]=0;H^=zw[w];if(x){dec[w]=x;printf("depth %d: first move %s -> %s for the opponent (first move %s)",d,wn[w].c_str(),x==1?"WIN":"LOSS",x==1?"loses":"WINS");show(c);}}
   printf("d=%d nodes %lld t=%.1f  empty-state W %d L %d\n",d,nodes,double(clock()-t0)/CLOCKS_PER_SEC,nw,nl);fflush(stdout);
 }
 if(a>3){ for(int s=0;s<nS;s++){C c;int x=0;for(auto&q:Wc[s])if(ok(q)){x=1;c=q;break;} if(!x)for(auto&q:Lc[s])if(ok(q)){x=-1;c=q;break;} if(x){printf("%s %s",sn[s].c_str(),x==1?"W":"L");show(c);}}}
}
