// brute-force test of the reduction rules on small random abstract games (one-way conv, multi-copy groups, interval boxes)
// usage: fuzz_rules N seed
#include "ax.hpp"
#include <random>
using namespace ax;
struct Game { int S,G; std::vector<int> end,size,mul; std::vector<std::vector<u8>> can; int states;
  std::vector<signed char> memo; // y*states+code
  int val(int y,int code,const std::vector<u8>*dead){ signed char&m=memo[y*states+code]; if(m>=0) return m; int r=0; for(int g=0;g<G&&!r;g++) if(can[g][y]&&!(dead&&(*dead)[g])&&code/mul[g]%(size[g]+1)) if(!val(end[g],code-mul[g],dead)) r=1; memo[y*states+code]=r; return r; } };
int main(int c,char**v){ int N=atoi(v[1]); std::mt19937 R(atoi(v[2])); auto rnd=[&](int n){return (int)(R()%n);};
  struct Cfg{const char*n;int f;}; std::vector<Cfg> cf={{"closure",F_CLOSURE},{"odd loops at y -> W",F_ODD_Y},{"odd loops, 1 door dropped",F_ODD_DOOR},{"even loops at y dropped",F_EVEN_Y},{"even loops, 1 door, dropped",F_EVEN_DOOR},{"ALL rules together",F_ALL},
   {"end loops (rule 5)",F_TERM},{"end loops + closure",F_TERM|F_CLOSURE},{"WRONG end loops, other exits ignored",F_ALL|X_TERM_EXIT},{"WRONG end loops, count not exact",F_ALL|X_TERM_INEXACT},{"WRONG shared word counted as loop",F_ALL|X_SHARED_LOOP},{"WRONG two doors allowed",F_ALL|X_TWO_DOORS},{"WRONG loops not exact (hi used)",F_ALL|X_INEXACT},{"WRONG V from lo=0 words",F_ALL|X_WEAK_V},{"GENERALISED even loops, any doors",F_ALL|X_EVEN_ANYDOOR}};
  int C=cf.size(); std::vector<i64> boxes(C),fire(C),win(C),lose(C),bad(C),st(C),drop(C),deepbad(C),fsh(C),fiv(C),fmu(C); i64 games=0,sharedgames=0,totstates=0;
  for(int it=0;it<N;it++){ Game g; g.S=2+rnd(5); std::vector<int> cv(g.S); for(int i=0;i<g.S;i++) cv[i]=i; 
    for(int i=0;i<g.S;i++) if(rnd(3)==0) cv[i]=rnd(g.S); // one-way; a chain a->b->c is applied only once, as in the game
    g.G=1+rnd(9); int mu=1; int maxw=0; bool sh=false; g.states=1; std::vector<int> first;
    for(int i=0;i<g.G;i++){ int f=rnd(g.S),e=rnd(5)<2?f:rnd(g.S); if(rnd(6)==0){ for(int a=0;a<g.S;a++) if(cv[a]!=a&&rnd(2)){f=cv[a];e=rnd(2)?a:f;break;} }
      int sz=rnd(3)?1:1+rnd(4); if(maxw+sz>13||mu*(sz+1)>4000) sz=1; if(mu*(sz+1)>8000){g.G=i;break;} maxw+=sz;
      std::vector<u8> cn(g.S,0); int k=0; for(int a=0;a<g.S;a++) if(a==f||cv[a]==f){cn[a]=1;k++;} if(k>1) sh=true;
      g.can.push_back(cn); g.end.push_back(e); g.size.push_back(sz); g.mul.push_back(mu); mu*=sz+1; first.push_back(f); }
    g.states=mu; g.memo.assign(g.S*mu,-1); games++; sharedgames+=sh; totstates+=mu;
    Board B; B.init(g.S); for(int i=0;i<g.G;i++){ std::vector<int> s; for(int a=0;a<g.S;a++) if(g.can[i][a]) s.push_back(a); B.add(s,g.end[i],g.size[i]); }
    Reducer rd(B);
    for(int bx=0;bx<6;bx++){ std::vector<u8> lo(g.G),hi(g.G); int style=rnd(4); for(int i=0;i<g.G;i++){ int s=g.size[i]; int a=rnd(s+1),b=rnd(s+1); if(a>b)std::swap(a,b); if(style==0) b=a; else if(style==1&&rnd(3)) b=a=s; else if(style==2&&rnd(3)){b=s;a=std::min(a+1,s);} lo[i]=a;hi[i]=b; }
      std::vector<int> codes; std::function<void(int,int)> rec=[&](int i,int cd){ if(i==g.G){codes.push_back(cd);return;} for(int k=lo[i];k<=hi[i];k++) rec(i+1,cd+k*g.mul[i]); }; rec(0,0);
      for(int y=0;y<g.S;y++) for(int q=0;q<C;q++){ i64 f0=0; for(int k=0;k<7;k++)f0+=rd.fired[k]; Verdict d=rd.run(y,lo.data(),hi.data(),cf[q].f); i64 f1=0; for(int k=0;k<7;k++)f1+=rd.fired[k]; boxes[q]++; if(f1==f0&&d!=WIN) continue; fire[q]++; { bool a=false,b=codes.size()>1,m=false; for(int h=0;h<g.G;h++) if(hi[h]){ if(hi[h]>1)m=true; if(B.src[h].size()>1)a=true; } fsh[q]+=a;fiv[q]+=b;fmu[q]+=m; } if(d==WIN)win[q]++; if(d==LOSE)lose[q]++;
        bool b1=false,b2=false; 
        for(int cd:codes){ st[q]++; int t=g.val(y,cd,nullptr); if(d!=OPEN){ if(t!=(d==WIN)) b1=true; continue; }
          int r=0; for(int h=0;h<g.G;h++) if(g.can[h][y]&&!rd.dead[h]&&cd/g.mul[h]%(g.size[h]+1)&&!g.val(g.end[h],cd-g.mul[h],nullptr)) r=1; if(r!=t) b1=true; }
        if(b1) bad[q]++;
        if(d==OPEN&&q<6&&codes.size()<=300){ // stronger claim used in the proof: every position reachable in the reduced game keeps its value
          drop[q]++; Game h=g; std::fill(h.memo.begin(),h.memo.end(),-1); std::vector<u8> D=rd.dead; std::set<int> seen; std::vector<int> stk; for(int cd:codes) if(seen.insert(y*g.states+cd).second) stk.push_back(y*g.states+cd);
          while(!stk.empty()){ int z=stk.back(); stk.pop_back(); int s=z/g.states,cd=z%g.states; if(h.val(s,cd,&D)!=g.val(s,cd,nullptr)) b2=true; for(int k=0;k<g.G;k++) if(g.can[k][s]&&!D[k]&&cd/g.mul[k]%(g.size[k]+1)){ int w=g.end[k]*g.states+cd-g.mul[k]; if(seen.insert(w).second) stk.push_back(w);} }
          if(b2) deepbad[q]++; } } } }
  printf("games %lld (with a word playable from >=2 syllables: %lld), states total %lld\n",(long long)games,(long long)sharedgames,(long long)totstates);
  for(int q=0;q<C;q++) printf("%-34s box-tests %lld fired %lld (WIN %lld LOSE %lld) of these: with one-way shared words %lld, true intervals %lld, multi-copy %lld; states checked %lld  WRONG BOXES %lld | reachable-position check: %lld boxes, wrong %lld\n",cf[q].n,(long long)boxes[q],(long long)fire[q],(long long)win[q],(long long)lose[q],(long long)fsh[q],(long long)fiv[q],(long long)fmu[q],(long long)st[q],(long long)bad[q],(long long)drop[q],(long long)deepbad[q]);
}
