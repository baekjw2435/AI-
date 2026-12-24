// usage: ax_main dict X.syl X.grp X.q [options] < cert   (options: --mutate N seed | --contra)
#include "axs.hpp"
#include <fstream>
#include <random>
#include <chrono>
using namespace ax;
static std::ifstream op(const char*p){ std::ifstream f(p,std::ios::binary); if(!f) throw Refuse(std::string("cannot open ")+p); return f; }
int main(int c,char**v){ try{
  setvbuf(stdout,0,_IOLBF,0); auto t0=std::chrono::steady_clock::now(); auto el=[&]{return std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();};
  if(c<5){puts("args");return 2;}
  int mut=0,seed=1; bool contra=false; for(int i=5;i<c;i++){ std::string a=v[i]; if(a=="--mutate"){mut=atoi(v[i+1]);seed=atoi(v[i+2]);i+=2;} else if(a=="--contra") contra=true; else throw Refuse("option"); }
  Checker K; auto fd=op(v[1]),fs=op(v[2]),fg=op(v[3]),fq=op(v[4]); K.loadBoard(fd,fs,fg);
  std::vector<std::string> ql; for(auto&l:lines(fq)) if(!words(l).empty()) ql.push_back(l); if(ql.size()!=1) throw Refuse("expected exactly one query line"); auto Q=K.loadQuery(ql[0]); if(const char*b=getenv("BLOCK")) K.setSeal(ql[0],b);
  printf("board: %zu dict words, %d syllables, %d groups\n",K.dict.size(),K.B.S,K.B.G);
  K.loadCert([](char*b,size_t n){return fread(b,1,n,stdin);}); if(ferror(stdin)) throw Refuse("read error");
  i64 nl=0,nw=0; for(auto&b:K.box) (b.res?nw:nl)++;
  printf("loaded %zu boxes (L %lld, W %lld), %zu conditions, %zu kid hints; n-field mismatches %lld; dangling kid ids %lld  [%.1fs]\n",K.box.size(),(long long)nl,(long long)nw,K.cs.size(),K.ks.size(),(long long)K.nMismatch,(long long)K.danglingKids,el());
  std::vector<u8> how; K.solve(&how);
  i64 cnt[2][4]={}; for(size_t i=0;i<K.box.size();i++) cnt[K.box[i].res][K.ok[i]?how[i]:0]++;
  const char*nm[4]={"REJECTED","move","closure","loop/door/even"};
  for(int h=0;h<4;h++) printf("  %-15s L %8lld  W %8lld  total %8lld\n",nm[h],(long long)cnt[0][h],(long long)cnt[1][h],(long long)(cnt[0][h]+cnt[1][h]));
  printf("re-judgements after rejections %d  [%.1fs]\n",K.passes-1,el());
  // query: any accepted box containing it; then walk everything it depends on and re-judge
  std::vector<u32> roots; i64 rejRoot=0; for(u32 i=0;i<K.box.size();i++) if(K.contains(i,Q)){ if(K.ok[i]) roots.push_back(i); else rejRoot++; }
  bool proved=false;
  if(!roots.empty()){ std::vector<u8> seen(K.box.size(),0); std::vector<u32> st{roots[0]}; seen[roots[0]]=1; i64 n=0,h2[4]={},bad=0;
    while(!st.empty()){ u32 i=st.back(); st.pop_back(); n++; std::vector<u32> u; int h=K.judge(K.view(i),&u); h2[h]++; if(!h||!K.ok[i]) bad++; for(u32 k:u){ if(!K.ok[k]) bad++; if(!seen[k]){seen[k]=1;st.push_back(k);} } }
    printf("query: %zu accepted boxes contain it (first id %lld); depends on %lld boxes (move %lld, closure %lld, loop %lld), bad %lld\n",roots.size(),(long long)K.ids[roots[0]],(long long)n,(long long)h2[1],(long long)h2[2],(long long)h2[3],(long long)bad); proved=bad==0; }
  else printf("query: no accepted box contains it (%lld rejected ones do)\n",(long long)rejRoot);
  printf("QUERY %s hole %s seal %s\nELAPSED %.1fs\n",proved?"PROVED":"NOT PROVED",K.rd->hole>=0?getenv("HOLE"):"none",K.rd->seal?getenv("BLOCK"):"none",el());
  if(contra){ // two accepted boxes on the same syllable with opposite results must be disjoint
    std::vector<std::vector<u32>> P[2]; P[0].resize(K.B.S);P[1].resize(K.B.S); for(u32 i=0;i<K.box.size();i++) if(K.ok[i]) P[K.box[i].res][K.box[i].y].push_back(i);
    double tot=0; for(int s=0;s<K.B.S;s++) tot+=(double)P[0][s].size()*P[1][s].size(); printf("contra: %.3g pairs\n",tot); double done=0; i64 hit=0; bool full=true; std::mt19937_64 R(seed);
    std::vector<std::pair<u32,int>> todo; for(int s=0;s<K.B.S;s++) for(u32 a:P[0][s]) todo.push_back({a,s}); std::shuffle(todo.begin(),todo.end(),R); double lim=el()+200;
    std::vector<u32> pr; for(auto&z:todo){ if(el()>lim){full=false;break;} auto V=K.view(z.first); K.put(V); for(u32 b:P[1][z.second]){ done++; const Cond*q=K.cs.data()+K.box[b].c0; int n=K.box[b].cn; bool dis=false; for(int j=0;j<n;j++) if(K.lo[q[j].g]>q[j].hi||K.hi[q[j].g]<q[j].lo){dis=true;break;} if(!dis){hit++; if(hit<5) printf("CONTRADICTION ids %lld %lld\n",(long long)K.ids[z.first],(long long)K.ids[b]);} } K.unput(V); }
    printf("contra: checked %.4g pairs (%s), contradictions %lld [%.1fs]\n",done,full?"all":"random subset",(long long)hit,el()); }
  if(mut){ std::mt19937 R(seed); auto rnd=[&](size_t n){return (size_t)(R()%n);};
    std::vector<u32> good; for(u32 i=0;i<K.box.size();i++) if(K.ok[i]) good.push_back(i);
    // each mutation is applied to one copy of one box and that box alone is re-judged against the unmodified rest
    enum{FLIP,WLO,WHI,DROP,SWAP,REPL,NK}; const char*mn[NK]={"flip result","widen lo by 1","widen hi by 1","drop one kid","swap two kids' ids","kid -> random box"};
    i64 tr[NK]={},ca[NK]={},sv[NK][4]={},why[NK][4]={}; const char*wn[4]={"group unreachable or unusable in the reduced game","group removed by closure/loop rules","still inside every needed kid",""};
    for(int m=0;m<NK;m++) for(int t=0;t<mut;t++){ for(int tries=0;tries<1000;tries++){ u32 i=good[rnd(good.size())]; auto V=K.view(i); std::vector<Cond> c2(V.c,V.c+V.cn); std::vector<Kid> k2(V.k,V.k+V.kn); auto V2=V; bool can=false; int mg=-1;
        if(m==FLIP){V2.res^=1;can=true;}
        else if(m==WLO||m==WHI){ std::vector<int> cand; for(int j=0;j<V.cn;j++) if(m==WLO?c2[j].lo>0:c2[j].hi<K.B.size[c2[j].g]) cand.push_back(j); if(!cand.empty()){ int j=cand[rnd(cand.size())]; if(m==WLO)c2[j].lo--; else c2[j].hi++; mg=c2[j].g; can=true; } }
        else if(m==DROP&&V.kn){ size_t a=rnd(k2.size()); mg=k2[a].g; k2.erase(k2.begin()+a); can=true; }
        else if(m==SWAP&&V.kn>=2){ size_t a=rnd(V.kn),b=rnd(V.kn); if(a!=b&&k2[a].box!=k2[b].box){std::swap(k2[a].box,k2[b].box);mg=k2[a].g;can=true;} }
        else if(m==REPL&&V.kn){ size_t a=rnd(V.kn); u32 b=rnd(K.box.size()); if(b!=k2[a].box){k2[a].box=b;mg=k2[a].g;can=true;} }
        if(!can) continue; V2.c=c2.data();V2.k=k2.data();V2.kn=k2.size(); int h=K.judge(V2); tr[m]++; if(!h)ca[m]++; else { sv[m][h]++; int w=2; if(mg>=0&&h>1){ K.put(V2); K.rd->run(V2.y,K.lo.data(),K.hi.data(),h==2?F_CLOSURE:F_ALL); if(K.rd->dead[mg]) w=1; else if(!K.rd->act[mg]) w=0; K.unput(V2); } why[m][w]++; } break; } }
    for(int m=0;m<NK;m++) printf("MUT %-20s tried %lld caught %lld survived %lld (move %lld closure %lld loop %lld)\n",mn[m],(long long)tr[m],(long long)ca[m],(long long)(tr[m]-ca[m]),(long long)sv[m][1],(long long)sv[m][2],(long long)sv[m][3]), printf("      survivors: %lld %s; %lld %s; %lld %s\n",(long long)why[m][0],wn[0],(long long)why[m][1],wn[1],(long long)why[m][2],wn[2]);
    // damage seen from the parent: flip / narrow the box a parent uses, re-judge the parent
    for(int m=0;m<2;m++){ i64 T=0,C=0; for(int t=0;t<mut;t++) for(int tries=0;tries<1000;tries++){ u32 i=good[rnd(good.size())]; std::vector<u32> u; K.judge(K.view(i),&u); if(u.empty()) continue; u32 k=u[rnd(u.size())]; Box&b=K.box[k];
        if(m==0){ b.res^=1; T++; if(!K.judge(K.view(i))) C++; b.res^=1; }
        else { if(!b.cn) continue; Cond&q=K.cs[b.c0+rnd(b.cn)]; if(q.lo==q.hi) continue; Cond s=q; if(rnd(2)) q.lo++; else q.hi--; T++; if(!K.judge(K.view(i))) C++; q=s; }
        break; }
      printf("MUT parent of %s: tried %lld caught %lld\n",m?"kid narrowed by 1":"flipped kid",(long long)T,(long long)C); }
    // query mutations
    if(!roots.empty()){ auto T=words(ql[0]); std::vector<std::string> D(K.dict.begin(),K.dict.end()); std::set<std::string> U(T.begin()+2,T.end()); i64 t1=0,c1=0,same=0,t2=0,c2=0,t3=0,c3=0,t4=0,c4=0;
      auto prov=[&](const Checker::Query&q){ for(u32 i=0;i<K.box.size();i++) if(K.ok[i]&&K.contains(i,q)) return true; return false; };
      auto join=[&](const std::vector<std::string>&t){std::string s;for(auto&x:t)s+=x+" ";return s;};
      int nq=std::min(mut,300);
      for(int t=0;t<nq;t++){ auto T2=T; std::string w=D[rnd(D.size())]; size_t a=2+rnd(T.size()-2); if(U.count(w)) continue; if(K.wgrp[w]==K.wgrp[T[a]]) {same++;continue;} T2[a]=w; t1++; if(!prov(K.loadQuery(join(T2)))) c1++;
        auto T3=T; T3.erase(T3.begin()+a); t2++; if(!prov(K.loadQuery(join(T3)))) c2++;
        auto T4=T; T4.push_back(w); t3++; if(!prov(K.loadQuery(join(T4)))) c3++; }
      auto T5=T; T5[1]=T[1]=="W"?"L":"W"; t4++; if(!prov(K.loadQuery(join(T5)))) c4++;
      printf("MUT query: replace a used word: tried %lld caught %lld (same-group skipped %lld); remove a used word: %lld/%lld; add a used word: %lld/%lld; flip W/L: %lld/%lld\n",(long long)t1,(long long)c1,(long long)same,(long long)c2,(long long)t2,(long long)c3,(long long)t3,(long long)c4,(long long)t4); } }
  return proved?0:1;
 }catch(const Refuse&e){ printf("REFUSED: %s\n",e.what()); return 3; } }
