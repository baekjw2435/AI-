#include "solver.h"
int main(int c,char**v){ string D="/home/user/AI-/.work/research/guopsaem_root/theory/2026-12-22/"; auto W=readw(D+"루트단어_2276.txt"); TT tt;tt.init(22);
  vector<string> B,F; for(auto&w:W)(w.substr(0,3)=="면"?F:B).push_back(w); printf("words %zu blocked %zu first %zu\n",W.size(),B.size(),F.size());
  double t0=now();
  set<string> last,all; for(auto&w:W){auto d=dec8(w);last.insert(enc8(d.back()));all.insert(enc8(d.back()));all.insert(enc8(d[0]));}
  int w=0,l=0,u=0; string ls; map<string,int> val; for(auto&s:all){ Solver S(B,{s},&tt); S.deadline=now()+10; int a=S.start(S.vid[dec8(s)[0]]); if(!a)a=S.solve(); val[s]=a; bool inl=last.count(s); if(!inl||s=="면"){printf("[extra %s:%d]",s.c_str(),a);continue;} if(a==1)w++;else if(a==2){l++;ls+=s+" ";}else u++; }
  printf("\nlast-syllables except 면: win %d lose %d undecided %d (%.1fs)\nlose: %s\n",w,l,u,now()-t0,ls.c_str());
  auto run=[&](set<string> used,const char*nm){ printf("%s:",nm); for(auto&f:F){ auto d=dec8(f); string s=enc8(d.back()); vector<string> X;for(auto&x:B)if(!used.count(x))X.push_back(x); if(X.size()+used.size()!=B.size())printf("(!)"); Solver S(X,{s},&tt); S.deadline=now()+15; int a=S.start(S.vid[d.back()]); if(!a)a=S.solve(); printf(" %s=%s",f.c_str(),a==1?"B승":a==2?"B패":"?"); } printf(" (%.1fs)\n",now()-t0); };
  run({}, "first words"); run({"꾼둑","둑슨","슨몽","몽탄면"},"used4"); run({"객꾼","꾼둑","둑슨","슨몽","몽탄면"},"used5"); }
