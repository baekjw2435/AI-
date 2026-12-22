// own solver: weak df-pn on edge-multigraph with permanent W/L propagation, single-door-loop rule, reachability pruning
#include <bits/stdc++.h>
#include <time.h>
using namespace std;
typedef unsigned long long u64; typedef unsigned int u32;
static double now(){timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
static vector<u32> dec8(const string&s){vector<u32>r;for(size_t i=0;i<s.size();){unsigned char c=s[i];if(c<0x80){r.push_back(c);i++;}else if(c<0xE0){r.push_back((c&31)<<6|(s[i+1]&63));i+=2;}else if(c<0xF0){r.push_back((c&15)<<12|(s[i+1]&63)<<6|(s[i+2]&63));i+=3;}else{r.push_back(0);i+=4;}}return r;}
static string enc8(u32 c){string s;s+=char(0xE0|c>>12);s+=char(0x80|(c>>6&63));s+=char(0x80|(c&63));return s;}
static u32 conv(u32 s){ if(s<0xAC00||s>=0xAC00+11172)return s; u32 c=s-0xAC00;int i=c/588,v=c/28%21,t=c%28;
  // vowels: 0ㅏ1ㅐ2ㅑ3ㅒ4ㅓ5ㅔ6ㅕ7ㅖ8ㅗ9ㅘ10ㅙ11ㅚ12ㅛ13ㅜ14ㅝ15ㅞ16ㅟ17ㅠ18ㅡ19ㅢ20ㅣ
  bool na=(v==0||v==1||v==8||v==11||v==13||v==18), ya=(v==2||v==6||v==7||v==12||v==17||v==20);
  if(i==5&&na)return 0xAC00+2*588+v*28+t; if((i==2||i==5)&&ya)return 0xAC00+11*588+v*28+t; return s;}
static vector<string> readw(const string&f){ifstream in(f);vector<string>r;string s;while(getline(in,s)){while(!s.empty()&&(s.back()=='\r'||s.back()==' '||s.back()=='\n'))s.pop_back();if(!s.empty())r.push_back(s);}return r;}

struct TTE{u64 key;u32 phi,del;};
static const u32 INF=1u<<30;
struct TT{ vector<TTE> t; u64 mask; u64 stored=0;
  void init(int lg){t.assign(1ull<<lg,TTE{0,0,0});mask=(1ull<<lg)-1;}
  void clear(){fill(t.begin(),t.end(),TTE{0,0,0});stored=0;}
  bool get(u64 k,u32&p,u32&d){u64 b=(k*0x9E3779B97F4A7C15ull>>20)&mask&~3ull;for(int i=0;i<4;i++)if(t[b+i].key==k){p=t[b+i].phi;d=t[b+i].del;return true;}return false;}
  static u64 worth(const TTE&e){ if(!e.key)return 0; if(e.phi==0||e.del==0)return 1ull<<40; return (u64)e.phi+e.del;}
  void put(u64 k,u32 p,u32 d){u64 b=(k*0x9E3779B97F4A7C15ull>>20)&mask&~3ull;int w=0;u64 bw=~0ull;for(int i=0;i<4;i++){if(t[b+i].key==k){w=i;break;}u64 x=worth(t[b+i]);if(x<bw){bw=x;w=i;}}
    if(t[b+w].key!=k&&bw==(1ull<<40)) w=k>>60&3; t[b+w]=TTE{k,p,d};stored++;}
};
struct Solver{
  // vertices
  vector<u32> vs; unordered_map<u32,int> vid; int n=0,m=0;
  vector<int> ef,et,ec; // edges: first-syllable code index(raw), target vertex, initial count
  vector<vector<int>> out,in,src; vector<vector<string>> ew; vector<char> recv;
  // state
  vector<int> cnt,outn,indeg; vector<char> st; u64 H=0; int cur=-1; vector<array<u64,64>> z; vector<u64> zv;
  struct Tr{int k,i,o;}; vector<Tr> tr; vector<int> qL,qW,qD; TT*tt; bool useDoor=true;
  u64 nodes=0; double deadline=1e300; bool abortf=false;
  vector<int> bq; vector<char> seen;
  int gv(u32 c){auto it=vid.find(c);if(it!=vid.end())return it->second;int i=vs.size();vid[c]=i;vs.push_back(c);return i;}
  Solver(const vector<string>&W,const vector<string>&starts,TT*t,u64 seed=12345):tt(t){
    map<pair<int,int>,int> em; recv.clear();
    vector<char> rc; auto mark=[&](int v){if((int)rc.size()<=v)rc.resize(v+1,0);rc[v]=1;};
    for(auto&s:starts)mark(gv(dec8(s)[0]));
    for(auto&w:W){auto d=dec8(w);int f=gv(d[0]),l=gv(d.back());mark(l);auto k=make_pair(f,l);auto it=em.find(k);if(it==em.end()){em[k]=m++;ef.push_back(f);et.push_back(l);ec.push_back(1);ew.push_back({w});}else{ec[it->second]++;ew[it->second].push_back(w);}}
    n=vs.size();rc.resize(n,0);recv=rc;out.resize(n);in.resize(n);src.resize(m);
    for(int v=0;v<n;v++)if(recv[v]){u32 c=conv(vs[v]);for(int e=0;e<m;e++)if(vs[ef[e]]==vs[v]||vs[ef[e]]==c){out[v].push_back(e);src[e].push_back(v);}}
    for(int e=0;e<m;e++)in[et[e]].push_back(e);
    mt19937_64 r(seed);z.resize(m);for(auto&a:z){a[0]=0;for(int i=1;i<64;i++)a[i]=r();}zv.resize(n);for(auto&x:zv)x=r();
    cnt=ec;outn.assign(n,0);indeg.assign(n,0);st.assign(n,0);seen.assign(n,0);
    for(int e=0;e<m;e++){if(cnt[e]>63)abort();H^=z[e][cnt[e]];indeg[et[e]]+=cnt[e];for(int v:src[e])outn[v]++;}
  }
  void setc(int e,int c){ int o=cnt[e]; if(o==c)return; tr.push_back({0,e,o}); H^=z[e][o]^z[e][c]; cnt[e]=c; indeg[et[e]]+=c-o; qD.push_back(et[e]);
    if(c==0) for(int v:src[e]) { --outn[v]; if(st[v]==0){ if(outn[v]==0)qL.push_back(v); else if(outn[v]==1&&v!=cur)qS.push_back(v);} } }
  vector<int> qS,ot; static bool capOn(){static bool b=!getenv("NOCAP");return b;}
  void sets(int v,int s){ tr.push_back({1,v,st[v]}); st[v]=s; }
  void undo(size_t mk){ while(tr.size()>mk){auto t=tr.back();tr.pop_back(); if(t.k==0){int e=t.i;H^=z[e][cnt[e]]^z[e][t.o];indeg[et[e]]+=t.o-cnt[e];if(cnt[e]==0)for(int v:src[e])outn[v]++;cnt[e]=t.o;}else st[t.i]=t.o;} qL.clear();qW.clear();qD.clear();qS.clear();}
  // loop at X playable only from X (among undecided receivable vertices); returns loop edge or -1
  int soleLoop(int x){ int l=-1; for(int e:out[x])if(cnt[e]&&et[e]==x){ if(l>=0||cnt[e]!=1)return -1; l=e; } if(l<0)return -1; for(int v:src[l])if(v!=x&&st[v]==0)return -1; return l; }
  bool prop(){ bool ch=false; while(1){
      if(!qL.empty()){int v=qL.back();qL.pop_back(); if(st[v]||outn[v])continue; sets(v,2);ch=true; for(int e:in[v])if(cnt[e])for(int u:src[e])if(st[u]==0){sets(u,1);qW.push_back(u);} continue;}
      if(!qW.empty()){int v=qW.back();qW.pop_back(); for(int e:in[v])if(cnt[e]){setc(e,0);ch=true;} continue;}
      if(!qD.empty()){int x=qD.back();qD.pop_back(); if(!useDoor||x==cur||st[x]||indeg[x]!=2)continue; int l=soleLoop(x); if(l<0)continue; for(int e:in[x])if(e!=l&&cnt[e]){setc(e,0);ch=true;} continue;}
      if(!qS.empty()){int v=qS.back();qS.pop_back(); if(st[v]||outn[v]!=1||v==cur)continue; int l=soleLoop(v); if(l<0)continue; sets(v,1);qW.push_back(v);ch=true; continue;}
      break;} return ch; }
  // returns 1 receiver wins, 2 receiver loses, 0 undecided ; reduces
  int reduce(){ while(1){ prop(); if(st[cur])return st[cur];
      if(useDoor&&indeg[cur]==1&&soleLoop(cur)>=0)return 1;
      bq.clear();bq.push_back(cur);seen[cur]=1;for(size_t i=0;i<bq.size();i++)for(int e:out[bq[i]])if(cnt[e]&&!seen[et[e]]){seen[et[e]]=1;bq.push_back(et[e]);}
      bool ch=false; for(int e=0;e<m;e++)if(cnt[e]){bool r=false;for(int v:src[e])if(seen[v]&&st[v]==0){r=true;break;} if(!r){setc(e,0);ch=true;}}
      for(int v:bq)seen[v]=0;
      // unreachable vertices with outn 0 may be queued: harmless
      if(ch)continue;
      if(capOn()){ ot.assign(n,0); static thread_local vector<int> mu; mu.clear(); for(int e=0;e<m;e++)if(cnt[e]){for(int v:src[e])ot[v]+=cnt[e]; if(cnt[e]>1)mu.push_back(e);} 
        for(int e:mu){ int c1=ot[et[e]]+1,c2=0; for(int v:src[e])if(st[v]==0)c2+=indeg[v]+(v==cur); int c=min(c1,c2); if(c<cnt[e]){setc(e,max(c,1));ch=true;} } }
      if(!ch)return 0; } }
  int start(int v){ cur=v; qL.clear();qW.clear();qD.clear();qS.clear(); for(int x=0;x<n;x++){if(recv[x]&&outn[x]==0&&!st[x])qL.push_back(x);qD.push_back(x);qS.push_back(x);} return reduce(); }
  int play(int e){ int old=cur; cur=et[e]; setc(e,cnt[e]-1); if(old!=cur){qD.push_back(old);qS.push_back(old);} return reduce(); }
  u64 key(){return H^zv[cur];}
  struct Ch{int e;u64 k;u32 phi,del;int o;};
  void mid(u32 tp,u32 td,u32&rp,u32&rd){ // node undecided & reduced
    nodes++; if((nodes&255)==0&&now()>deadline)abortf=true;
    u64 K=key(); vector<Ch> c; 
    for(int e:out[cur])if(cnt[e]){ size_t mk=tr.size();int oc=cur; int r=play(e); u64 k=key(); int o=outn[cur]; undo(mk);cur=oc; if(r==2){tt->put(K,0,INF);rp=0;rd=INF;return;} if(r==1)continue; c.push_back({e,k,1,(u32)max(1,o),o}); }
    while(1){ if(abortf){rp=rd=1;return;}
      u32 b1=INF,b2=INF,mx=0;int bi=-1,k=0; 
      for(size_t i=0;i<c.size();i++){auto&x=c[i];u32 p,d;if(tt->get(x.k,p,d)){x.phi=p;x.del=d;} if(x.phi==0)continue; k++; mx=max(mx,x.phi>=INF?INF:x.phi); if(x.del<b1||(x.del==b1&&bi>=0&&x.phi<c[bi].phi)){b2=b1;b1=x.del;bi=i;}else if(x.del<b2)b2=x.del;}
      u32 P=k?b1:INF, D=k?min<u32>(INF,mx+(k-1)):0; if(P==0)D=INF; 
      if(P==0||D==0||P>=tp||D>=td){tt->put(K,P,D);rp=P;rd=D;return;}
      u32 cp=td>=INF?INF:td-(k-1); u32 cd=min<u32>(tp,b2>=INF?INF:b2+b2/4+1);
      Ch&x=c[bi]; size_t mk=tr.size();int oc=cur; play(x.e); u32 p,d; mid(cp,cd,p,d); undo(mk);cur=oc; x.phi=p;x.del=d; 
      if(!abortf&&p&&d){} 
    } }
  // solve at current reduced state: 1 receiver wins,2 loses,0 timeout
  int solve(){ if(st[cur])return st[cur]; if(useDoor&&indeg[cur]==1&&soleLoop(cur)>=0)return 1; u32 p,d; if(tt->get(key(),p,d)){if(p==0)return 1;if(d==0)return 2;} abortf=false; mid(INF,INF,p,d); if(abortf)return 0; return p==0?1:2; }
};
