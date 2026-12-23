// end-to-end: tiny real-hangul dictionaries -> text files -> the checker library -> compare every accepted box / query with an exact word-level solver
// usage: fuzz_e2e N seed
#include "ax.hpp"
#include <random>
#include <sstream>
using namespace ax;
// independent copy of the sound-change table, taken literally from the spec
static std::map<int,int> ctab; static int cp(const std::string&s,size_t i){return ((s[i]&15)<<12)|((s[i+1]&63)<<6)|(s[i+2]&63);}
static std::string u8s(int c){std::string r;r+=char(0xE0|c>>12);r+=char(0x80|(c>>6&63));r+=char(0x80|(c&63));return r;}
static void init(){ std::string a="랴려료류리례라래로루르뢰녀뇨뉴니",b="야여요유이예나내노누느뇌여요유이"; for(size_t i=0;i<a.size();i+=3) for(int k=0;k<28;k++) ctab[cp(a,i)+k]=cp(b,i)+k; }
static int cnv(int c){auto i=ctab.find(c);return i==ctab.end()?c:i->second;}
int main(int c,char**v){ init(); for(int u=0xAC00;u<=0xD7A3;u++) if(conv(u)!=cnv(u)){puts("CONV MISMATCH");return 1;} puts("conv() agrees with the literal table on all 11172 syllables");
  int N=atoi(v[1]); std::mt19937 R(atoi(v[2])); auto rnd=[&](int n){return (int)(R()%n);};
  std::vector<std::string> pool={"락","낙","니","이","리","력","역","녁","가","각","라","나","령","영","녕","로","노","류","유","뉴"};
  i64 dicts=0,nb=0,acc=0,accFalse=0,accHow[4]={},trueRej=0,falseTot=0,q1=0,qp=0,qbad=0; enum{NM=6}; const char*mn[NM]={"flip","widen lo","widen hi","drop kid","swap kids","replace kid"}; i64 mt[NM]={},mc[NM]={},ms[NM]={},mfalse=0, mwholeFalse=0, muttrue[NM]={};
  for(int it=0;it<N;it++){
    int ns=2+rnd(4); std::vector<std::string> P=pool; std::shuffle(P.begin(),P.end(),R); if(rnd(2)){ // force related syllables
      static const std::vector<std::vector<std::string>> fam={{"락","낙"},{"니","이","리"},{"력","역","녁"},{"라","나"},{"령","영","녕"},{"로","노"},{"류","유","뉴"}}; auto&f=fam[rnd(fam.size())]; std::vector<std::string> P2(f.begin(),f.end()); for(auto&x:P) if(!std::count(P2.begin(),P2.end(),x)) P2.push_back(x); P=P2; }
    P.resize(std::max(ns,2)); int nw=3+rnd(5); std::set<std::string> W; for(int i=0;i<nw;i++){ std::string a=P[rnd(ns)],b=rnd(3)?P[rnd(ns)]:a; if(rnd(8)==0) a=pool[rnd(pool.size())]; W.insert(a+u8s(0xAC00+rnd(11172))+b); }
    std::vector<std::string> D(W.begin(),W.end()); int n=D.size();
    std::vector<int> syls; for(auto&s:P){int x=cp(s,0); if(!std::count(syls.begin(),syls.end(),x))syls.push_back(x);} std::shuffle(syls.begin(),syls.end(),R);
    // exact solver on bitmasks of unused words
    int S=syls.size(); std::vector<int> f(n),e(n); for(int i=0;i<n;i++){f[i]=cp(D[i],0);e[i]=std::find(syls.begin(),syls.end(),cp(D[i],D[i].size()-3))-syls.begin();}
    std::vector<std::vector<int>> can(n,std::vector<int>(S)); for(int i=0;i<n;i++)for(int s=0;s<S;s++) can[i][s]=f[i]==syls[s]||f[i]==cnv(syls[s]);
    std::vector<std::vector<char>> val(1<<n,std::vector<char>(S,0)); for(int m=0;m<1<<n;m++)for(int s=0;s<S;s++)for(int i=0;i<n;i++) if(m>>i&1&&can[i][s]&&!val[m^(1<<i)][e[i]]) val[m][s]=1;
    // groups: maximal classes, sometimes split; unplayable words sometimes left out
    std::map<std::pair<std::vector<int>,int>,std::vector<int>> cl; for(int i=0;i<n;i++) cl[{can[i],e[i]}].push_back(i); std::vector<std::vector<int>> G; for(auto&k:cl){ bool un=!std::count(k.first.first.begin(),k.first.first.end(),1); if(un&&rnd(2)) continue; auto w=k.second; if(w.size()>1&&rnd(4)==0){ int h=1+rnd(w.size()-1); G.push_back({w.begin(),w.begin()+h}); G.push_back({w.begin()+h,w.end()}); } else G.push_back(w); } std::shuffle(G.begin(),G.end(),R); int g=G.size();
    std::string sd,ss,sg; for(auto&w:D) sd+=w+"\n"; for(int x:syls) ss+=u8s(x)+" "; for(auto&k:G){ for(int i:k) sg+=D[i]+" "; sg.back()='\n'; }
    // table on count vectors: representative mask
    std::vector<int> mul(g+1,1); for(int i=0;i<g;i++) mul[i+1]=mul[i]*(G[i].size()+1); int M=mul[g]; std::vector<int> rep(M); for(int k=0;k<M;k++){int m=0;for(int i=0;i<g;i++){int q=k/mul[i]%(G[i].size()+1);for(int j=0;j<q;j++)m|=1<<G[i][j];}rep[k]=m;}
    struct Bx{int y,res;std::vector<int> lo,hi;std::vector<std::pair<int,int>> kids;}; std::vector<Bx> X;
    auto truth=[&](const Bx&b){ int s=0; for(int k=0;k<M;k++){ bool in=true; for(int i=0;i<g&&in;i++){int q=k/mul[i]%(G[i].size()+1); if(q<b.lo[i]||q>b.hi[i])in=false;} if(in) s|=val[rep[k]][b.y]?2:1; if(s==3)break; } return s; }; // 1 all L, 2 all W, 3 mixed
    if((i64)M*S<=500&&rnd(4)) for(int k=0;k<M;k++)for(int s=0;s<S;s++) if(rnd(10)){ Bx b;b.y=s;for(int i=0;i<g;i++){int q=k/mul[i]%(G[i].size()+1);b.lo.push_back(q);b.hi.push_back(q);} b.res=truth(b)==2; X.push_back(b);} 
    int nr=80; for(int t=0;t<nr;t++){ Bx b;b.y=rnd(S);int st=rnd(3);for(int i=0;i<g;i++){int s=G[i].size();int p=rnd(s+1),q=rnd(s+1);if(p>q)std::swap(p,q);if(st==1&&rnd(2)){p=0;q=s;}if(st==2)q=rnd(2)?p:q;b.lo.push_back(p);b.hi.push_back(q);} int tr=truth(b); if(tr==3){ if(rnd(4)) continue; b.res=rnd(2);} else b.res=tr==2; if(rnd(15)==0) b.res^=1; X.push_back(b);} 
    if(X.empty()||g==0) continue; dicts++;
    auto incl=[&](const Bx&b,int h,const Bx&k){ for(int i=0;i<g;i++){int l=b.lo[i],u=b.hi[i]; if(i==h){l=std::max(l,1)-1;u--;} if(l<k.lo[i]||u>k.hi[i]) return false;} return true; };
    for(auto&b:X){ for(int h=0;h<g;h++) if(can[G[h][0]][b.y]&&(b.res?b.lo[h]>=1:b.hi[h]>=1)){ std::vector<int> cd; for(int j=0;j<(int)X.size();j++) if(X[j].y==e[G[h][0]]&&X[j].res!=b.res&&incl(b,h,X[j])) cd.push_back(j); int z=std::min((int)cd.size(),1+rnd(2)); for(int q=0;q<z;q++) b.kids.push_back({h,cd[rnd(cd.size())]}); if(rnd(20)==0) b.kids.push_back({rnd(g),rnd(X.size())}); } std::shuffle(b.kids.begin(),b.kids.end(),R); }
    std::vector<int> id(X.size()); for(size_t i=0;i<id.size();i++) id[i]=i*3+7; std::shuffle(id.begin(),id.end(),R);
    auto text=[&](const std::vector<Bx>&Y){ std::string t; for(size_t i=0;i<Y.size();i++){ auto&b=Y[i]; std::string cs; int k=0; for(int j=0;j<g;j++){ int s=G[j].size(); if(b.lo[j]==0&&b.hi[j]==s) continue; k++; cs+=" "+std::to_string(j)+","+std::to_string(b.lo[j])+","+(b.hi[j]==s&&(i&1)?"-1":std::to_string(b.hi[j])); } t+=std::to_string(id[i])+" "+std::to_string(b.y)+" "+std::to_string(b.res)+" "+std::to_string(k)+cs+" |"; for(auto&q:b.kids) t+=" "+std::to_string(q.first)+","+std::to_string(id[q.second]); t+="\n"; } return t; };
    auto check=[&](const std::vector<Bx>&Y,Checker&K,std::vector<u8>&how){ std::istringstream a(sd),b(ss),d(sg); K.loadBoard(a,b,d); std::string t=text(Y); size_t p=0; K.loadCert([&](char*o,size_t z){ size_t w=std::min(z,t.size()-p); memcpy(o,t.data()+p,w); p+=w; return w; }); K.solve(&how); };
    Checker K; std::vector<u8> how; check(X,K,how);
    for(size_t i=0;i<X.size();i++){ nb++; int tr=truth(X[i]); bool good=tr==(X[i].res?2:1); if(!good) falseTot++; if(K.ok[i]){acc++;accHow[how[i]]++; if(!good) accFalse++;} else if(good) trueRej++; }
    for(int t=0;t<5;t++){ int m=(1<<n)-1; std::string q=u8s(syls[rnd(S)]); int y=std::find(syls.begin(),syls.end(),cp(q,0))-syls.begin(); int res=rnd(2); q+=res?" W":" L"; for(int i=0;i<n;i++) if(rnd(2)){m^=1<<i;q+=" "+D[i];} auto Q=K.loadQuery(q); q1++; for(u32 i=0;i<X.size();i++) if(K.ok[i]&&K.contains(i,Q)){ qp++; if(val[m][y]!=res) qbad++; break; } }
    for(int kind=0;kind<NM;kind++){ auto Y=X; int j=-1; for(int tr=0;tr<50&&j<0;tr++){ int i=rnd(X.size()); if(!K.ok[i]) continue; auto&b=Y[i]; 
        if(kind==0){b.res^=1;j=i;} else if(kind==1||kind==2){ int h=rnd(g); if(kind==1&&b.lo[h]>0){b.lo[h]--;j=i;} if(kind==2&&b.hi[h]<(int)G[h].size()){b.hi[h]++;j=i;} }
        else if(kind==3&&!b.kids.empty()){ b.kids.erase(b.kids.begin()+rnd(b.kids.size())); j=i; } else if(kind==4&&b.kids.size()>1){ int p=rnd(b.kids.size()),q=rnd(b.kids.size()); if(b.kids[p].second!=b.kids[q].second){std::swap(b.kids[p].second,b.kids[q].second);j=i;} } else if(kind==5&&!b.kids.empty()){ b.kids[rnd(b.kids.size())].second=rnd(X.size()); j=i; } }
      if(j<0) continue; Checker K2; std::vector<u8> h2; check(Y,K2,h2); mt[kind]++; if(truth(Y[j])==(Y[j].res?2:1)) muttrue[kind]++; if(!K2.ok[j]) mc[kind]++; else { ms[kind]++; if(truth(Y[j])!=(Y[j].res?2:1)) mfalse++; } for(size_t i=0;i<Y.size();i++) if(K2.ok[i]&&truth(Y[i])!=(Y[i].res?2:1)) mwholeFalse++; }
  }
  printf("dictionaries %lld, boxes %lld (false claims among them %lld)\naccepted %lld (move %lld closure %lld loop %lld), ACCEPTED BUT FALSE %lld; true but rejected (missing kids etc.) %lld\nqueries %lld, proved %lld, PROVED BUT FALSE %lld\n",(long long)dicts,(long long)nb,(long long)falseTot,(long long)acc,(long long)accHow[1],(long long)accHow[2],(long long)accHow[3],(long long)accFalse,(long long)trueRej,(long long)q1,(long long)qp,(long long)qbad);
  for(int m=0;m<NM;m++) printf("mutation %-12s tried %lld (mutated claim actually still true: %lld) caught %lld survived %lld\n",mn[m],(long long)mt[m],(long long)muttrue[m],(long long)mc[m],(long long)ms[m]);
  printf("survivors that are false: %lld; false boxes accepted anywhere in mutated files: %lld\n",(long long)mfalse,(long long)mwholeFalse);
}
