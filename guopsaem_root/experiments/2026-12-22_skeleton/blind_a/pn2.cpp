#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned u32;
int n,m,st0; vector<string> sn,wn; vector<int> cv,wsrc,wt; vector<vector<int>> out_,in_,pred_;
vector<u64> zw,zs; vector<char> used; u64 H=0;
// static: 0 unknown 1 L 2 W
static int stv[300],cntN[300],loopc[300]; static int qu[300];

static char al[2304]; static int inn_[300],outc[300],nlp[300],undS[300]; static char unre[300]; vector<int> excl;
// al[w]: word still relevant (unused, playable at an undecided reachable node, not a proven losing move)
static int cur_;
static int dq[6000]; 
void stat(){
  int qt=0,qh=0; // queue of decided nodes / events: code x (decided), 1000+x (unreachable)
  for(int w=0;w<m;w++)al[w]=!used[w];
  for(int x=0;x<n;x++){stv[x]=0;unre[x]=0;int c=0,l=0;for(int w:out_[x])if(al[w]){if(wt[w]==x)l++;else c++;}cntN[x]=c;loopc[x]=l;}
  for(int x=0;x<n;x++){int c=0;for(int w:in_[x])if(al[w]){bool lp=(wsrc[w]==x||cv[x]==wsrc[w]);if(!lp||!excl[w])c++;}inn_[x]=c;}
  // dead sources
  auto srcdead=[&](int s){for(int p:pred_[s])if(!stv[p]&&!unre[p])return false;return true;};
  auto push=[&](int c){dq[qt++]=c;};
  auto decCnt=[&](int w){for(int p:pred_[wsrc[w]])if(!stv[p]&&wt[w]!=p){if(--cntN[p]==0){stv[p]=(loopc[p]&1)?2:1;push(p);}}};
  auto chk=[&](int x){ if(x==cur_||stv[x]||unre[x])return;
     if(inn_[x]==0){unre[x]=1;push(1000+x);return;}
     if(inn_[x]==1&&(loopc[x]&1)){ // loops must be exclusive
        int u=-1;for(int w:in_[x])if(al[w]){bool lp=(wsrc[w]==x||cv[x]==wsrc[w]);if(lp&&!excl[w])return;if(!lp)u=w;}
        if(u<0)return; al[u]=0;inn_[x]=0;unre[x]=1;push(1000+x);decCnt(u);}
  };
  for(int x=0;x<n;x++)if(cntN[x]==0&&!stv[x]){stv[x]=(loopc[x]&1)?2:1;push(x);}
  for(int x=0;x<n;x++)chk(x);
  while(qh<qt){int e=dq[qh++];int y=e%1000;
    if(e<1000){ if(stv[cur_])return;
      for(int w:in_[y])if(al[w]&&wt[w]==y){bool any=false;
        if(stv[y]==1){for(int p:pred_[wsrc[w]])if(!stv[p]){stv[p]=2;push(p);}}
        else {al[w]=0;decCnt(w);} }
    }
    // words whose every source is dead vanish
    for(int w:out_[y])if(al[w]&&wt[w]!=y&&srcdead(wsrc[w])){al[w]=0;int t=wt[w];if(!stv[t]&&!unre[t]){bool lp=(wsrc[w]==t||cv[t]==wsrc[w]);if(!lp||!excl[w]){inn_[t]--;chk(t);}}}
  }
  if(!stv[cur_]&&inn_[cur_]==0&&(loopc[cur_]&1)){bool ok=true;for(int w:out_[cur_])if(!used[w]&&wt[w]==cur_&&!excl[w])ok=false;if(ok)stv[cur_]=2;}
}
struct E{u64 k;u32 pn,dn;}; vector<E> tt; u64 mask; 
const u32 INF=1000000000;
E* look(u64 k){E*e=&tt[k&mask];for(int i=0;i<4;i++)if(e[i].k==k)return &e[i];return nullptr;}
void store(u64 k,u32 p,u32 d){E*e=&tt[k&mask];int b=0;u32 bs=~0u;for(int i=0;i<4;i++){if(e[i].k==k||!e[i].k){b=i;break;}u32 s=(e[i].pn==0||e[i].dn==0)?INF:e[i].pn+e[i].dn; if(s<bs){bs=s;b=i;}}e[b]={k,p,d};}
long nodes=0; clock_t T0; double TL; bool stop_=false;
u64 key(int x){return H^zs[x];}
// phi/delta of mover: phi=0 mover wins ; delta=0 mover loses
struct C{int w;u64 k;};
void mid(int x,u32 phi,u32 del,u32&rp,u32&rd){
  nodes++; if((nodes&255)==0&&double(clock()-T0)/CLOCKS_PER_SEC>TL)stop_=true;
  cur_=x;stat();
  if(stv[x]){ if(stv[x]==2){rp=0;rd=INF;}else{rp=INF;rd=0;} store(key(x),rp,rd);return;}
  vector<C> cs; set<int> seen;
  for(int w:out_[x])if(!used[w]&&(al[w]||wt[w]==x)){ // drop moves into statically winning nodes (except loops)
     // identical words (same source letter & target) : keep one
     int id=wsrc[w]*1000+wt[w]; if(!seen.insert(id).second)continue;
     cs.push_back({w,(H^zw[w])^zs[wt[w]]});}
  while(true){
    u32 bd=INF,b2=INF; u64 sp=0; int bi=-1; u32 bphi=0;
    for(size_t i=0;i<cs.size();i++){E*e=look(cs[i].k);u32 p=1,d=1; if(e){p=e->pn;d=e->dn;}
      // child mover phi=p delta=d : my phi=min child delta ; my delta=sum child phi
      sp+=p; if(d<bd){b2=bd;bd=d;bi=i;bphi=p;}else if(d<b2)b2=d;}
    if(sp>INF)sp=INF; if(bd==0)sp=INF; if(sp==0)bd=INF;
    if(bd>=phi||sp>=del||stop_||bd==0||sp==0){rp=bd;rd=sp;store(key(x),rp,rd);return;}
    u32 cphi=(u32)min<u64>(INF,(u64)del-sp+bphi), cdel=min(phi,(u32)min<u64>(INF,(u64)b2+1+b2/8));
    int w=cs[bi].w; used[w]=1;H^=zw[w];u32 a,b;mid(wt[w],cphi,cdel,a,b);used[w]=0;H^=zw[w];
    if(stop_){rp=bd;rd=sp;return;}
  }
}
int main(int c,char**v){ifstream f("g.txt");f>>n>>m>>st0;sn.resize(n);cv.resize(n);for(int i=0;i<n;i++)f>>sn[i]>>cv[i];wn.resize(m);wsrc.resize(m);wt.resize(m);out_.resize(n);in_.resize(n);pred_.resize(n);
 for(int i=0;i<n;i++){pred_[i].push_back(i);} for(int i=0;i<n;i++)if(cv[i]>=0)pred_[cv[i]].push_back(i);
 mt19937_64 r(7);for(int i=0;i<m;i++){f>>wn[i]>>wsrc[i]>>wt[i];in_[wt[i]].push_back(i);zw.push_back(r());for(int p:pred_[wsrc[i]])out_[p].push_back(i);}
 for(int i=0;i<n;i++)zs.push_back(r());used.assign(m,0);excl.assign(m,1);for(int i=0;i<m;i++)for(int p:pred_[wsrc[i]])if(p!=wt[i])excl[i]=0;
 TL=atof(v[1]); int lg=22; 
 // args: TL then sequences "w1,w2,..": evaluate position after these words
 for(int a=2;a<c;a++){ if(tt.empty()){tt.assign((1ull<<lg)+8,{0,0,0});mask=(1ull<<lg)-1;} string s=v[a],t;stringstream ss(s);int x=st0;bool free_=false;if(s.find(":")!=string::npos){getline(ss,t,':');x=find(sn.begin(),sn.end(),t)-sn.begin();free_=true;}H=0;fill(used.begin(),used.end(),0);
  while(getline(ss,t,',')){int w=find(wn.begin(),wn.end(),t)-wn.begin();if(w==m){cout<<"no word "<<t<<endl;return 1;}bool ok=false;for(int q:out_[x])if(q==w&&!used[w])ok=true;if(!ok&&!free_){cout<<"illegal "<<t<<endl;return 1;}used[w]=1;H^=zw[w];if(!free_)x=wt[w];}
  nodes=0;stop_=false;T0=clock();u32 p=1,d=1;while(!stop_&&p&&d)mid(x,INF,INF,p,d);
  cout<<s<<" at "<<sn[x]<<": "<<(p==0?"MOVER WINS":d==0?"MOVER LOSES":"unknown")<<" pn="<<p<<" dn="<<d<<" nodes="<<nodes<<" t="<<double(clock()-T0)/CLOCKS_PER_SEC<<endl;}
}
