#include "solver3.h"
int main(int c,char**v){ string D="/home/user/AI-/.work/research/guopsaem_root/theory/2026-12-22/"; auto W=readw(D+"루트단어_2276.txt"); TT tt;tt.init(22);
  vector<string> B,F; for(auto&w:W)(w.substr(0,3)=="면"?F:B).push_back(w);
  int from=atoi(v[1]),to=atoi(v[2]); double t0=now();
  for(int i=from;i<to&&i<(int)F.size();i++){ auto d=dec8(F[i]); string s=enc8(d.back()); Solver S(B,{s},&tt); int sv=S.vid[d.back()]; int tested=0,un=0; string cr; 
    for(int e=0;e<S.m;e++){ size_t mk=S.tr.size(); S.qL.clear();S.qW.clear();S.qD.clear(); S.setc(e,S.cnt[e]-1); S.deadline=now()+10; int a=S.start(sv); if(!a)a=S.solve(); S.undo(mk); tested+=S.ew[e].size(); if(a==2){for(auto&x:S.ew[e])cr+=" "+x;} if(!a)un++; }
    printf("%s: tested words %d undecided %d critical:%s (%.1fs)\n",F[i].c_str(),tested,un,cr.empty()?" 없음":cr.c_str(),now()-t0); fflush(stdout);} }
