// df-pn with certificates. usage: pn secs_per_target target... ; target = comma-separated played words starting from 면 (first is A's move), or "@s" = empty state, player at syllable s
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
int nS,nW,root; vector<string> sn,wn; vector<vector<int>> mv; vector<int> to;
struct C{vector<int>K,D;int d;};
vector<C> pool; vector<vector<int>> Wc,Lc; vector<char> U; u64 H=0; vector<u64> zw,zs;
struct E{unsigned p,q;int c;}; unordered_map<u64,E> T; const unsigned INF=1000000000u;
long long nodes=0; double tl; clock_t t0; bool stop_=false;
static bool ok(const C&c){for(int k:c.K)if(U[k])return false;for(int d:c.D)if(!U[d])return false;return true;}
static void norm(vector<int>&v){sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());}
int scan(vector<int>&L){int n=L.size();int lim=0;for(int i=n-1;i>=0&&lim<300;i--,lim++)if(ok(pool[L[i]])){int id=L[i]; if(i<n-150){swap(L[i],L[min(n-1,i+(n-i)/2)]);} return id;}return -1;}
int addc(vector<int>&L,C&&c){pool.push_back(move(c));L.push_back(pool.size()-1);return pool.size()-1;}
E look(int s){ // evaluation of state (s,U); proven via certs
  u64 key=H^zs[s]; auto it=T.find(key); if(it!=T.end()&&(it->second.p==0||it->second.q==0))return it->second;
  int c=scan(Wc[s]); if(c>=0){E e{0,INF,c};T[key]=e;return e;} c=scan(Lc[s]); if(c>=0){E e{INF,0,c};T[key]=e;return e;}
  if(it!=T.end())return it->second;
  unsigned n=0;for(int w:mv[s])n+=!U[w];
  if(!n){C cc;cc.D=mv[s];norm(cc.D);cc.d=0;int id=addc(Lc[s],move(cc));E e{INF,0,id};T[key]=e;return e;}
  return E{1,n,-1}; // proof number for W : 1 , disproof ~ n
}
// p = proof number that player to move wins; q = that he loses
void mid(int s,unsigned tp,unsigned tq){
  nodes++; if((nodes&255)==0&&double(clock()-t0)/CLOCKS_PER_SEC>tl){stop_=true;} if(stop_)return;
  u64 key=H^zs[s]; vector<int> m;for(int w:mv[s])if(!U[w])m.push_back(w);
  // merge symmetric words? (kept separate: words are distinct objects)
  while(true){ unsigned P=INF;u64 Q=0;int b=-1;unsigned bp=INF,b2=INF,bq=0;int win=-1,wc=-1;
    for(int w:m){U[w]=1;H^=zw[w];E e=look(to[w]);U[w]=0;H^=zw[w]; // child: opponent
      unsigned cp=e.q,cq=e.p; if(cp==0){win=w;wc=e.c;break;}
      Q=min<u64>(INF,Q+cq); if(cq==0)continue; if(cp<bp){b2=bp;bp=cp;b=w;bq=cq;}else if(cp<b2)b2=cp; }
    if(win>=0){C c;c.K=pool[wc].K;c.K.push_back(win);norm(c.K);for(int x:pool[wc].D)if(x!=win)c.D.push_back(x);c.d=pool[wc].d+1;int id=addc(Wc[s],move(c));T[key]=E{0,INF,id};return;}
    if(b<0){C c;c.d=0;for(int w:m){U[w]=1;H^=zw[w];E e=look(to[w]);U[w]=0;H^=zw[w];const C&x=pool[e.c];c.K.insert(c.K.end(),x.K.begin(),x.K.end());for(int y:x.D)if(y!=w)c.D.push_back(y);c.d=max(c.d,x.d+1);}
      for(int w:mv[s])if(U[w])c.D.push_back(w);norm(c.K);norm(c.D);int id=addc(Lc[s],move(c));T[key]=E{INF,0,id};return;}
    P=bp; if(Q>=INF)Q=INF-1; T[key]=E{P,(unsigned)Q,-1};
    if(P>=tp||Q>=tq)return;
    unsigned ntq=min(tp,(unsigned)min<u64>(INF,(u64)b2+1+b2/4)); unsigned ntp=(unsigned)min<u64>(INF,(u64)tq-Q+bq);
    U[b]=1;H^=zw[b];mid(to[b],ntp,ntq);U[b]=0;H^=zw[b]; if(stop_)return; }
}
void show(const C&c){printf("depth %d K(%zu)={",c.d,c.K.size());int n=0;for(int k:c.K)if(n++<80)printf("%s ",wn[k].c_str());printf("} D={");n=0;for(int k:c.D)if(n++<80)printf("%s ",wn[k].c_str());printf("}\n");}
int nb;
void tree(int s,int ind,int maxi){ // print winner's strategy tree
  E e=look(s); if(e.p&&e.q){printf("%*s?? unproven\n",ind,"");return;} vector<int>m;for(int w:mv[s])if(!U[w])m.push_back(w);
  if(e.q==0){ if(m.empty()){printf("%*s(no word at %s)\n",ind,"",sn[s].c_str());return;} for(int w:m){if(ind/2>=maxi){printf("%*s...\n",ind,"");return;}printf("%*s- %s\n",ind,"",wn[w].c_str());U[w]=1;H^=zw[w];tree(to[w],ind+2,maxi);U[w]=0;H^=zw[w];} }
  else { for(int w:m){U[w]=1;H^=zw[w];E x=look(to[w]);if(x.q==0){printf("%*s=> %s\n",ind,"",wn[w].c_str());tree(to[w],ind+2,maxi);U[w]=0;H^=zw[w];return;}U[w]=0;H^=zw[w];} printf("%*s(cert-only win at %s)\n",ind,"",sn[s].c_str()); mid(s,INF,INF);} }
int main(int a,char**v){ tl=0; double per=atof(v[1]); bool tr=getenv("TREE"); int mi=tr?atoi(getenv("TREE")):0; ifstream f("enc.txt"); f>>nS>>nW>>root; mv.resize(nS);sn.resize(nS);
 for(int i=0;i<nS;i++){int k;f>>sn[i]>>k;mv[i].resize(k);for(int&x:mv[i])f>>x;} wn.resize(nW);to.resize(nW);for(int i=0;i<nW;i++)f>>wn[i]>>to[i];
 mt19937_64 r(1);zw.resize(nW);zs.resize(nS);for(auto&x:zw)x=r();for(auto&x:zs)x=r();U.assign(nW,0);Wc.resize(nS);Lc.resize(nS);t0=clock();
 map<string,int> S;for(int i=0;i<nS;i++)S[sn[i]]=i; map<string,int> WI;for(int i=0;i<nW;i++)WI[wn[i]]=i;
 vector<string> tg; for(int i=2;i<a;i++){string t=v[i]; if(t=="@ALL"){for(int s=0;s<nS;s++)tg.push_back("@"+sn[s]);} else if(t=="ROOT"){for(int w:mv[root])tg.push_back(wn[w]);} else tg.push_back(t);}
 for(auto&t:tg){ int s=root; vector<int> pl; if(t[0]=='@')s=S.at(t.substr(1)); else {stringstream ss(t);string x;while(getline(ss,x,',')){int w=WI.at(x); if(find(mv[s].begin(),mv[s].end(),w)==mv[s].end()||U[w]){printf("illegal %s\n",x.c_str());return 1;} U[w]=1;H^=zw[w];pl.push_back(w);s=to[w];}}
   stop_=false; T.clear(); T.reserve(1<<20); t0=clock(); tl=per; long long n0=nodes; E e=look(s); while(e.p&&e.q&&!stop_){mid(s,INF,INF);e=look(s);}
   printf("%s : player to move at %s %s  nodes %lld t %.1f ",t.c_str(),sn[s].c_str(),e.p==0?"WINS":e.q==0?"LOSES":"unknown",nodes-n0,double(clock()-t0)/CLOCKS_PER_SEC); if(e.p&&e.q)printf("pn %u dn %u\n",e.p,e.q);else {show(pool[e.c]); if(tr){stop_=false;tl=1e9;tree(s,2,mi);}}
   fflush(stdout); for(int w:pl){U[w]=0;H^=zw[w];} }
}
