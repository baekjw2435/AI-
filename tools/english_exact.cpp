// 영어 끄투 보호막전 끝까지 수읽기 (df-pn 증명 탐색). english_exact.bin 을 만드는 계산기.
//   단어 w 를 막 냈고 쓴 단어가 w 하나뿐일 때, 다음 사람이 보호막 S 로 두면 이기는지 지는지를 증명한다.
//   규칙: ·N ≥ min(보호막,10) 인 단어만 낼 수 있고, 한 수마다 보호막이 1 줄어 0에서 멈춘다.
//         ·N = 그 단어 뒤에 이을 수 있는 단어 수 (이미 쓴 단어와 그 단어 자신 제외). 낼 단어가 없으면 진다.
//   같은 무리(끝 글자가 같고, 이을 수 있는 자리도 같은 단어)는 서로 바꿔도 결과가 같아서 하나만 읽는다.
// 사용: english_exact 단어파일(정렬됨) S 몫번호 몫개수 제한초 출력파일 [층:앞층결과 ...]   (출력: 단어 결과  /  결과 1 = 다음 사람 승, 2 = 다음 사람 패, 0 = 모름)
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
static const int INF=1<<28;
vector<string> W; vector<int> cls;                       // 단어 → 무리
vector<int> cTail,cSize,cLoop; vector<vector<int>> cHold; // 무리: 끝 자리, 단어 수, 돌림, 들어가는 자리들
vector<vector<int>> R; vector<int> deg_;                 // 자리 → 이을 수 있는 무리들 / 단어 수
vector<int> usedC,uc; vector<u64> Z; u64 cur=0;
struct E{u64 k;int p,d;}; vector<E> tt; size_t MASK,filled=0; long long nodes=0,lim=0;
static inline u64 mix(u64 x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
static inline u64 keyOf(u64 h,int pos,int sh){u64 k=mix(h+0x9E3779B97F4A7C15ULL*(u64)(pos*16+sh+1));return k?k:1;}
static inline size_t slot(u64 k){size_t i=k&MASK;while(tt[i].k&&tt[i].k!=k)i=(i+1)&MASK;return i;}
int fp,fd;
vector<signed char> hint[16];   // 앞 층에서 확정한 결과(쓴 단어가 그 단어뿐일 때). 순서를 정하는 데만 쓰고 증명에는 쓰지 않는다
static void put(u64 k,int p,int d){size_t i=slot(k);if(!tt[i].k){if(filled*10>tt.size()*8){fill(tt.begin(),tt.end(),E{0,0,0});filled=0;i=slot(k);}tt[i].k=k;filled++;}tt[i].p=p;tt[i].d=d;fp=p;fd=d;}
static inline void add(int c){usedC[c]++;cur+=Z[c];for(int p:cHold[c])uc[p]++;}
static inline void sub(int c){usedC[c]--;cur-=Z[c];for(int p:cHold[c])uc[p]--;}
static void mid(int pos,int sh,int tp,int td){
  nodes++; u64 me=keyOf(cur,pos,sh); int need=min(sh,10),n=sh?sh-1:0;
  struct C{int c,p,d;}; vector<C> ch;
  for(int c:R[pos]){ if(usedC[c]>=cSize[c]) continue; int t=cTail[c],m=deg_[t]-uc[t]-cLoop[c];
    if(m<need) continue; if(m==0){put(me,0,INF);return;}
    size_t i=slot(keyOf(cur+Z[c],t,n));
    if(tt[i].k){ if(tt[i].d==0){put(me,0,INF);return;} ch.push_back({c,tt[i].p,tt[i].d}); } else { int h=hint[n].empty()?0:hint[n][c]; ch.push_back({c,1,h==2?m:h==1?1000000+m:m*12}); } }
  if(ch.empty()){put(me,INF,0);return;}
  for(;;){ int p=INF,p2=INF,b=-1; long long d=0;
    for(int i=0;i<(int)ch.size();i++){ int x=ch[i].d; if(x<p){p2=p;p=x;b=i;} else { if(x==p&&b>=0&&ch[i].p<ch[b].p) b=i; if(x<p2) p2=x; } d+=ch[i].p; }
    if(d>INF) d=INF;
    if(p==0){put(me,0,INF);return;}
    if(p>=tp||d>=td||d==0||nodes>=lim){put(me,p,(int)d);return;}
    int ntp=(int)min<long long>(INF,(long long)td-d+ch[b].p), ntd=min(tp,min(INF,p2+max(1,p2>>2)));
    int c=ch[b].c; add(c); mid(cTail[c],n,ntp,ntd); sub(c); ch[b].p=fp; ch[b].d=fd; } }
int main(int argc,char**v){
  ifstream f(v[1]); int S=atoi(v[2]),part=atoi(v[3]),parts=atoi(v[4]); double cap=atof(v[5]); string w;
  while(getline(f,w)){ while(!w.empty()&&isspace((unsigned char)w.back())) w.pop_back(); if(w.size()>=2) W.push_back(w); }
  unordered_map<string,int> pid; vector<string> pos; for(auto&x:W){ string t=x.size()==2?x:x.substr(x.size()-3); if(pid.emplace(t,(int)pos.size()).second) pos.push_back(t); }
  unordered_map<string,vector<int>> suf; for(int i=0;i<(int)pos.size();i++) if(pos[i].size()==3) suf[pos[i].substr(1)].push_back(i);
  map<pair<int,vector<int>>,int> cid; cls.resize(W.size()); int P=pos.size(); deg_.assign(P,0); R.resize(P); uc.assign(P,0);
  for(size_t i=0;i<W.size();i++){ const string&x=W[i]; vector<int> H; string a=x.substr(0,2); auto it=pid.find(a); if(it!=pid.end()) H.push_back(it->second);
    if(x.size()>=3&&(it=pid.find(x.substr(0,3)))!=pid.end()) H.push_back(it->second);
    auto s=suf.find(a); if(s!=suf.end()) H.insert(H.end(),s->second.begin(),s->second.end());
    sort(H.begin(),H.end()); H.erase(unique(H.begin(),H.end()),H.end()); for(int p:H) deg_[p]++;
    int t=pid[x.size()==2?x:x.substr(x.size()-3)]; auto q=cid.emplace(make_pair(t,H),(int)cTail.size());
    if(q.second){ cTail.push_back(t); cSize.push_back(0); cHold.push_back(H); cLoop.push_back(binary_search(H.begin(),H.end(),t)); for(int p:H) R[p].push_back(q.first->second); }
    cls[i]=q.first->second; cSize[cls[i]]++; }
  int C=cTail.size(); usedC.assign(C,0); mt19937_64 g(20261231); Z.resize(C); for(auto&z:Z) z=g(); tt.assign(1u<<22,E{0,0,0}); MASK=tt.size()-1;
  for(int a=7;a<argc;a++){ // 앞 층 결과 파일들: "층:파일"
    string z=v[a]; int L=stoi(z); ifstream h(z.substr(z.find(':')+1)); string x; int r; if(hint[L].empty()) hint[L].assign(C,0);
    while(h>>x>>r) hint[L][cls[lower_bound(W.begin(),W.end(),x)-W.begin()]]=r; }
  // 2글자 단어 자리(예: en)에서 자기 자신은 그 단어를 냈으니 usedC 로 빠진다.
  vector<int> todo,res(C,0); for(int c=0;c<C;c++) if(c%parts==part&&deg_[cTail[c]]-cLoop[c]>=min(S+(S>0),10)) todo.push_back(c);
  size_t all=todo.size(); auto T0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-T0).count();};
  // S=0 은 보호막 0과 1 두 경우의 다음 자리라서 ·N 조건 없이 모두 푼다
  if(S==0){ todo.clear(); for(int c=0;c<C;c++) if(c%parts==part) todo.push_back(c); all=todo.size(); }
  if(!hint[S].empty()){ vector<int> nx; for(int c:todo) if(!(res[c]=hint[S][c])) nx.push_back(c); todo.swap(nx); }   // 같은 층의 앞 결과가 있으면 이어서
  if(S>=7&&!hint[S-1].empty()){ vector<int> nx; for(int c:todo) for(int x:R[cTail[c]]) if(hint[S-1][x]==2){nx.push_back(c);break;} todo.swap(nx); }   // 7층부터는 다음 사람이 이길 만한 단어만
  sort(todo.begin(),todo.end(),[&](int a,int b){return deg_[cTail[a]]<deg_[cTail[b]];});   // 갈래가 적은 단어부터
  long long tot=0; for(long long bud=2000;!todo.empty()&&el()<cap;bud*=4){ vector<int> nx; for(size_t i=0;i<todo.size();i++){ int c=todo[i]; if(el()>=cap){nx.push_back(c);continue;}
      nodes=0; lim=bud; add(c); if(deg_[cTail[c]]-uc[cTail[c]]==0) res[c]=2; else { mid(cTail[c],S,INF,INF); res[c]=fp==0?1:fd==0?2:0; } sub(c); tot+=nodes; if(!res[c]) nx.push_back(c); }
    todo.swap(nx); fprintf(stderr,"S=%d 몫%d 한도 %lld: 남음 %zu/%zu  %.0fs\n",S,part,bud,todo.size(),all,el()); }
  ofstream o(v[6]); for(size_t i=0;i<W.size();i++) if(cls[i]%parts==part) o<<W[i]<<' '<<res[cls[i]]<<'\n';
  fprintf(stderr,"S=%d 단어 %zu 무리 %d 자리 %d, 푼 자리 수 %lld, %.0f만/초\n",S,W.size(),C,P,tot,tot/el()/1e4); }
