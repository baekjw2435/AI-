// word-level brute force from the definition, rules a-d. lists are arbitrary: lst[s] = mask of words syllable s may say; last[w]
#include <bits/stdc++.h>
using namespace std; typedef unsigned u; mt19937_64 R;
int rn(int a,int b){return a+R()%(b-a+1);}
struct B{int S,n; u lst[6]; int last[12]; int head[12]; };
struct Solver{ const B&b; u U; u F; u FP; vector<signed char> m; Solver(const B&b,u U,u F=0,u FP=0):b(b),U(U),F(F),FP(FP),m((size_t)(b.S*2)<<b.n,-1){}
 // does P win. F: O may say these for ever and their use is never recorded for O. FP: P may say these although O has used them (use by O forgotten, P's own use recorded)
 bool w(int s,u used,int t){ signed char&x=m[((size_t)used)*(b.S*2)+s*2+t]; if(x>=0) return x; bool r;
  if(t){ r=false; u a=b.lst[s]&U&~used; while(a&&!r){int i=__builtin_ctz(a);a&=a-1; r=w(b.last[i],used|1u<<i,0);} }
  else { r=true; u a=b.lst[s]&(~used|F); while(a&&r){int i=__builtin_ctz(a);a&=a-1; r=w(b.last[i],(FP>>i&1)?used:used|1u<<i,1);} }
  return m[((size_t)used)*(b.S*2)+s*2+t]=r; } };
B gen(int mode,int S=0,int n=0){ B b; b.S=S?S:rn(2,6); b.n=n?n:rn(3,11); memset(b.lst,0,sizeof b.lst); vector<u> H(b.S); for(int s=0;s<b.S;s++){ H[s]=1u<<s; }
 if(mode==4){ for(int s=1;s<b.S;s++) if(R()%2){ int r=rn(0,s-1); if(H[r]==(1u<<r)) H[s]|=1u<<r; } } else if(mode>=1){ int k=rn(1,2); while(k--){ int s=rn(0,b.S-1),h=rn(0,b.S-1); H[s]|=1u<<h; } } if(mode>=2&&mode<4){ int s=rn(0,b.S-1); if(R()%2) H[s]&=~(1u<<s); }
 for(int i=0;i<b.n;i++){ int h=rn(0,b.S-1),l=rn(0,b.S-1); if(R()%8==0) l=h; if(i&&R()%6==0){ h=b.head[i-1]; l=b.last[i-1]; } if(i&&R()%5==0){ h=b.last[i-1]; l=b.head[i-1]; } b.head[i]=h; b.last[i]=l; for(int s=0;s<b.S;s++) if(H[s]>>h&1) b.lst[s]|=1u<<i; }
 if(mode==3){ int k=rn(1,3); while(k--) b.lst[rn(0,b.S-1)]^=1u<<rn(0,b.n-1); } return b; }
string show(const B&b,u U,int s,int t,u mark=0){ string r="boards: "; for(int q=0;q<b.S;q++){ r+=char('a'+q); r+=":{"; for(int i=0;i<b.n;i++) if(b.lst[q]>>i&1){ r+="w"+to_string(i)+">"+char('a'+b.last[i])+((U>>i&1)?"":"(O only)")+((mark>>i&1)?"*":"")+" "; } r+="} "; } r+=string("start ")+char('a'+s)+(t?" P first":" O first"); return r; }
// keep smallest example for a label
struct Best{ int n=99,S=99; string s; long cnt=0; }; map<string,Best> ex; map<string,long> tot;
int live(const B&b){ u a=0; for(int s=0;s<b.S;s++) a|=b.lst[s]; return __builtin_popcount(a); }
int liveS(const B&b,int st){ set<int> q={st}; for(int s=0;s<b.S;s++) if(b.lst[s]) q.insert(s); for(int i=0;i<b.n;i++) for(int s=0;s<b.S;s++) if(b.lst[s]>>i&1) q.insert(b.last[i]); return q.size(); }
void hit(const string&k,const B&b,u U,int s,int t,u mark=0){ auto&e=ex[k]; e.cnt++; int n=live(b),S=liveS(b,s); if(n<e.n||(n==e.n&&S<e.S)){ e.n=n;e.S=S;e.s=show(b,U,s,t,mark); } }
B drop(const B&b,u M){ B c=b; for(int s=0;s<b.S;s++) c.lst[s]&=~M; return c; }
bool sub(u a,u b){return (a&~b)==0;}
// condition C on a pair (i: ..->b, j: ..->a): b may say j, a may say i, and list(a) within list(s) for each s that may say i, list(b) within list(s) for each s that may say j. lists without i,j
int condC(const B&b,int i,int j){ u M=1u<<i|1u<<j; int y=b.last[i],a=b.last[j]; int r=0; if(!(b.lst[y]>>j&1)) r|=1; if(!(b.lst[a]>>i&1)) r|=1; for(int s=0;s<b.S;s++){ if((b.lst[s]>>i&1)&&!sub(b.lst[a]&~M,b.lst[s])) r|=2; if((b.lst[s]>>j&1)&&!sub(b.lst[y]&~M,b.lst[s])) r|=2; } return r; }
int main(int c,char**v){ R.seed(atoi(v[1])); double TL=atof(v[2]); clock_t t0=clock(); long it=0;
 while(double(clock()-t0)/CLOCKS_PER_SEC<TL){ it++; int mode=rn(0,4); B b=gen(mode); u all=(1u<<b.n)-1; u U=0; int pr=rn(3,9); for(int i=0;i<b.n;i++) if(rn(1,10)<=pr) U|=1u<<i;
  Solver full(b,all), res(b,U); u U2=U|(R()&all); Solver res2(b,U2);
  for(int s=0;s<b.S;s++) for(int t=0;t<2;t++){ bool f=full.w(s,0,t),r=res.w(s,0,t),r2=res2.w(s,0,t); tot["a checks"]++; tot["a restricted P wins"]+=r; if(r&&!r2) hit("(a) P win lost when U grows",b,U,s,t); if(r2&&!f) hit("(a) P win restricted but not original",b,U2,s,t); if(!r&&f) hit("(a) restricted loss, original win (expected)",b,U,s,t); }
  // pairs
  for(int i=0;i<b.n;i++) for(int j=0;j<b.n;j++) if(i!=j){ bool lit=b.head[i]==b.last[j]&&b.head[j]==b.last[i]; bool loop=lit&&b.head[i]==b.last[i]; bool ret=(b.lst[b.last[i]]>>j&1)&&(b.lst[b.last[j]]>>i&1); if(!lit&&!ret) continue; if(mode==4&&lit){ tot["one-way initial-sound boards: literal pairs"]++; if(condC(b,i,j)) hit("one-way initial-sound: literal pair fails the condition",b,all,0,0,1u<<i|1u<<j); } if(loop&&i>j) continue; if(!loop&&i>j) continue; if(R()%3) continue;
    string K=lit?(loop?"(c) ":"(b) "):"(b/c, return pair only through a shared list) "; int cd=condC(b,i,j); string C=cd==0?"cond ok":(cd&1)?"cond fails: reply not sayable":"cond fails: list not contained"; u M=1u<<i|1u<<j; B d=drop(b,M); Solver fd(d,all),rd(d,U),ru(b,U|M); int inU=(U>>i&1)+(U>>j&1);
    for(int s=0;s<b.S;s++) for(int t=0;t<2;t++){ bool f=full.w(s,0,t),g=fd.w(s,0,t),r=res.w(s,0,t),q=rd.w(s,0,t),z=ru.w(s,0,t); tot[K+"checks, "+C]++; tot[K+"restricted P wins on reduced board, "+C]+=q;
      if(f!=g) hit(K+"ordinary winner changes, "+C,b,all,s,t,M);
      if(q&&!f) hit(K+"chain: reduced restricted P win but original O win, "+C,b,U,s,t,M);
      if(q&&!z) hit(K+"reduced restricted P win but not with U+pair on full board, "+C,b,U,s,t,M);
      tot[K+"naive checks, "+to_string(inU)+" of the two in U, "+C]++;
      if(q&&!r) hit(K+"naive: reduced says P, true restricted says O; "+to_string(inU)+" in U, "+C,b,U,s,t,M);
      if(!q&&r) hit(K+"naive: reduced says O, true restricted says P; "+to_string(inU)+" in U, "+C,b,U,s,t,M); } }
  // (d)
  u F=0; int pf=rn(1,7); for(int i=0;i<b.n;i++) if(rn(1,10)<=pf) F|=1u<<i;
  { u Us=U&~F; Solver d1(b,Us,F,F), d1r(b,Us); // strict: P never says an F word, use not recorded
    Solver d2(b,U,F,0); // P may say F words, but only if neither side used it (recorded); O never runs out
    Solver d3(b,U,F,F); // forgetting: P may say F word though O already said it
    for(int s=0;s<b.S;s++) for(int t=0;t<2;t++){ bool f=full.w(s,0,t),r=res.w(s,0,t),rs=d1r.w(s,0,t); bool x=d1.w(s,0,t),y=d2.w(s,0,t),z=d3.w(s,0,t); tot["d checks"]++; tot["d strict P wins"]+=x; tot["d2 P wins"]+=y; tot["d3 P wins"]+=z;
      if(x&&!rs) hit("(d) strict P win but restricted O win",b,Us,s,t,F); if(x&&!f) hit("(d) strict P win but original O win",b,Us,s,t,F); if(!x&&rs) hit("(d) strict O win though P wins the same restricted game (expected)",b,Us,s,t,F); if(!x&&f) hit("(d) strict O win though P wins original (expected)",b,Us,s,t,F);
      if(y&&!r) hit("(d2) O endless, use recorded for P: P win but restricted O win",b,U,s,t,F); if(z&&!r) hit("(d3) O endless and forgotten, P may say the word too: P win but restricted O win",b,U,s,t,F); if(z&&!f) hit("(d3) same, but original O win",b,U,s,t,F); } }
 }
 printf("boards %ld\n",it); for(auto&p:tot) printf("  %-90s %ld\n",p.first.c_str(),p.second); puts("EXAMPLES / VIOLATIONS"); for(auto&p:ex) printf("* %s\n    times %ld, smallest: %d words %d syllables: %s\n",p.first.c_str(),p.second.cnt,p.second.n,p.second.S,p.second.s.c_str()); }
