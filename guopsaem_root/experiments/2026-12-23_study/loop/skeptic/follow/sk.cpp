// independent test of 25-1 (copy theorem) and 25-2 (loop theorem), written from the statement only
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <chrono>
#include <cstring>
#include <algorithm>
using namespace std; typedef unsigned U; typedef long long ll; typedef unsigned long long ull;
int n,m; U S[16]; int T[16]; vector<U> V; // V[mask]=set of W syllables
void solve(){V.assign(1u<<m,0);for(U k=1;k<(1u<<m);k++){U r=0;for(U q=k;q;q&=q-1){int w=__builtin_ctz(q);if(!(V[k&~(1u<<w)]>>T[w]&1))r|=S[w];}V[k]=r;}}
struct Cst{U W,L;};
// W: a word in G to L ; L: all words of E go to W
void closeC(Cst&c,U G,U E){for(bool ch=true;ch;){ch=false;
  for(U q=G;q;q&=q-1){int w=__builtin_ctz(q);if((c.L>>T[w]&1)&&(S[w]&~c.W)){c.W|=S[w];ch=true;}}
  U esc=0;for(U q=E;q;q&=q-1){int w=__builtin_ctz(q);if(!(c.W>>T[w]&1))esc|=S[w];}
  U nl=((1u<<n)-1)&~esc&~c.W&~c.L;if(nl){c.L|=nl;ch=true;}}}
void marks(U R,U z,U cst,U&A,U&B,int stopAt=-1){B=1u<<z;A=0;for(bool ch=true;ch;){ch=false;for(U q=R;q;q&=q-1){int w=__builtin_ctz(q);U t=1u<<T[w];if(t&cst)continue;
  if((S[w]&B)&&!(A&t)){ if(stopAt==T[w])continue; A|=t;ch=true;} if((S[w]&A)&&!(B&t)){B|=t;ch=true;}}}}
bool has(U D,U P,U cW){for(U q=D;q;q&=q-1){int w=__builtin_ctz(q);if((S[w]&P)&&!(cW>>T[w]&1))return true;}return false;}
void pr(const char*h,U R,U D1,U D2,int z){printf("  %s z=%d:",h,z);for(int w=0;w<m;w++){U b=1u<<w;const char*c=(R&b)?"R":(D1&b)?"D1":(D2&b)?"D2":0;if(!c)continue;printf(" %s{",c);for(int y=0;y<n;y++)if(S[w]>>y&1)printf("%d",y);printf(">%d}",T[w]);}puts("");}
ll c1[8][3]; // [variant][cond ok, premise W, wrong]
const char*n1[8]={"THM 25-1","ctl: no condition","ctl: drop 'a has no D2'","ctl: drop 'b has no D1'","ctl: a/b swapped","ctl: const L uses exits of R only","",""};
ll cc=0,ccbad=0,nontriv=0,two=0,bothrole=0,tricky=0;int shown[32];
void test1(U R,U D1,U D2){
 Cst c{0,0};closeC(c,R,R|D1|D2);U K=c.W|c.L;U v1=V[R|D1],v2=V[R|D2];
 cc+=__builtin_popcount(K);ccbad+=__builtin_popcount((v1^c.W)&K)+__builtin_popcount((v2^c.W)&K);
 bool t2=false;for(U q=R|D1|D2;q;q&=q-1)if(__builtin_popcount(S[__builtin_ctz(q)])>1)t2=true;
 for(int z=0;z<n;z++)if(!(K>>z&1)){U A,B;marks(R,z,K,A,B);
  bool b1=!has(D1,B,c.W),a2=!has(D2,A,c.W);bool sw=!has(D1,A,c.W)&&!has(D2,B,c.W);
  bool ok[5]={b1&&a2,true,b1,a2,sw};bool p=v1>>z&1,q=v2>>z&1;
  for(int i=0;i<5;i++)if(ok[i]){c1[i][0]++;if(p){c1[i][1]++;if(!q){c1[i][2]++;if(shown[i]++<2)pr(n1[i],R,D1,D2,z);}}}
  if(ok[0]&&p){if(D1&&D2)nontriv++;if(t2)two++;if(A&B)bothrole++; if(has(D1,A,0)&&has(D2,B,0))tricky++;}
 }
 Cst e{0,0};closeC(e,R,R);U K2=e.W|e.L;for(int z=0;z<n;z++)if(!(K2>>z&1)){U A,B;marks(R,z,K2,A,B);if(!has(D1,B,e.W)&&!has(D2,A,e.W)){c1[5][0]++;if(v1>>z&1){c1[5][1]++;if(!(v2>>z&1)){c1[5][2]++;if(shown[5]++<2)pr(n1[5],R,D1,D2,z);}}}}
}
// ---- 25-2
ll c2[10][4]; // boards with a loop use, loop marks, closure-after marks , wrong marks
const char*n2[10]={"THM exact (s not on an a-seat; remove 1 loop)","THM literal (no word a-seat -> s; remove 1 loop)","reading: remove ALL own loops, any count","reading: remove ALL own loops, odd count","ctl: no condition","ctl: loops justify each other","ctl: parity misread, s not re-expanded","ctl: non-exclusive loop (two sources) allowed","ctl: loop word ignored, no loop needed",""};
U own(U M,int s,bool any){U r=0;for(U q=M;q;q&=q-1){int w=__builtin_ctz(q);if(T[w]==s&&((S[w]==(1u<<s))||(any&&(S[w]>>s&1)&&__builtin_popcount(S[w])>1)))r|=1u<<w;}return r;}
bool cond(int var,U M,int s,Cst c){U l=own(M,s,var==7);if(var==7){l=own(M,s,true)&~own(M,s,false);}
 if(var==8)l=own(M,s,false)?0:1u<<31; if(!l)return false;
 U rem=(var==2||var==3)?l:(var==8?0:(l&-l));if(var==3&&!(__builtin_popcount(l)&1))return false;if(var==4)return true;
 U R=M&~rem,A,B;U K=c.W|c.L;
 if(var==6){marks(R,s,K,A,B,s);for(U q=R;q;q&=q-1){int w=__builtin_ctz(q);if(T[w]==s&&(S[w]&A))return false;}return true;}
 marks(R,s,K,A,B);
 if(var==1){for(U q=R;q;q&=q-1){int w=__builtin_ctz(q);if(T[w]==s&&(S[w]&A))return false;}return true;}
 return !(A>>s&1);}
ll persist=0,persistbad=0,twol=0,loops2=0,evenret=0,litOnly=0,chain[8];
Cst run2(int var,U M,const int*ord,int&nl){Cst c{0,0};closeC(c,M,M);nl=0;
 if(var==5){U X=0;for(int s=0;s<n;s++)if(own(M,s,false)&&!((c.W|c.L)>>s&1))X|=1u<<s;
  for(bool ch=true;ch;){ch=false;for(int s=0;s<n;s++)if(X>>s&1){Cst d{c.W|(X&~(1u<<s)),c.L};closeC(d,M,M);if((d.W>>s&1))continue;if((d.L>>s&1)||!cond(0,M,s,d)){X&=~(1u<<s);ch=true;}}}
  nl=__builtin_popcount(X);c.W|=X;closeC(c,M,M);return c;}
 for(bool ch=true;ch;){ch=false;for(int i=0;i<n;i++){int s=ord[i];if((c.W|c.L)>>s&1)continue;if(cond(var,M,s,c)){c.W|=1u<<s;nl++;closeC(c,M,M);ch=true;break;}}}
 return c;}
vector<unsigned char> seen;
void dfs(U M,int y,Cst c){if((c.W|c.L)>>y&1){persist++;if((V[M]>>y&1)!=(c.W>>y&1))persistbad++;return;}
 unsigned char&f=seen[M*8+y];if(f)return;f=1;for(U q=M;q;q&=q-1){int w=__builtin_ctz(q);if(S[w]>>y&1)dfs(M&~(1u<<w),T[w],c);}}
void test2(U M,const int*ord,bool deep){U v=V[M];Cst base{0,0};closeC(base,M,M);
 for(int var=0;var<9;var++){int nl;Cst c=run2(var,M,ord,nl);if(!nl)continue;U K=c.W|c.L;c2[var][0]++;c2[var][1]+=nl;c2[var][2]+=__builtin_popcount(K)-__builtin_popcount(base.W|base.L)-nl;
  int bad=__builtin_popcount((v^c.W)&K);c2[var][3]+=bad;if(bad&&shown[10+var]++<2){pr(n2[var],M,0,0,__builtin_ctz((v^c.W)&K));}
  if(var==0){chain[min(nl,7)]++;for(U q=M;q;q&=q-1)if(__builtin_popcount(S[__builtin_ctz(q)])>1){twol++;break;}
   if(deep){seen.assign((size_t)8<<m,0);for(int y=0;y<n;y++)if(!(K>>y&1))dfs(M,y,c);}}
 }}
void report(double t){printf("time %.1fs\n",t);
 if(c1[0][0]){puts("25-1: variant | condition holds | and receiver wins R+D1 | loses R+D2 (WRONG)");for(int i=0;i<6;i++)printf("  %-36s %13lld %13lld %11lld\n",n1[i],c1[i][0],c1[i][1],c1[i][2]);
 printf("  constants checked (each on 2 boards) %lld wrong %lld; THM applications with D1,D2 both nonempty %lld, with a two-source word %lld, with a syllable on both seats %lld, with D1 at an a-seat and D2 at a b-seat %lld\n",cc,ccbad,nontriv,two,bothrole,tricky);}
 if(c2[0][0]||c2[4][0]){puts("25-2: variant | boards with >=1 loop mark | loop marks | extra closure marks | WRONG marks");for(int i=0;i<9;i++)printf("  %-52s %11lld %11lld %11lld %9lld\n",n2[i],c2[i][0],c2[i][1],c2[i][2],c2[i][3]);
 printf("  THM exact: boards with a two-source word %lld; boards by number of loop marks 1..: ",twol);for(int i=1;i<8;i++)printf("%lld ",chain[i]);printf("\n  marks re-checked at first contact later in play: %lld wrong %lld\n",persist,persistbad);}}
int main(int ac,char**av){ // mode n m seconds seed
 int mode=atoi(av[1]);n=atoi(av[2]);m=atoi(av[3]);double lim=atof(av[4]);mt19937_64 g(atoi(av[5]));auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 int ord[8];for(int i=0;i<8;i++)ord[i]=i;ll boards=0;bool done=true;
 if(mode<=2){ // exhaustive over multisets of exactly m word types; mode1:25-1 all 3-way splits; mode2: 25-2 full board
  vector<pair<U,int>> ty;for(U s=1;s<(1u<<n);s++)if(__builtin_popcount(s)<=2)for(int t=0;t<n;t++)ty.push_back({s,t});
  int N=ty.size();vector<int> ix(m,0);
  for(;;){for(int i=0;i<m;i++){S[i]=ty[ix[i]].first;T[i]=ty[ix[i]].second;}solve();boards++;U F=(1u<<m)-1;
   if(mode==1){for(U D=F;;D=(D-1)&F){for(U D1=D;;D1=(D1-1)&D){test1(F&~D,D1,D&~D1);if(!D1)break;}if(!D)break;}}
   else{for(int i=0;i<n;i++)ord[i]=i;test2(F,ord,true);if(n>1){reverse(ord,ord+n);test2(F,ord,false);}}
   int i=m-1;while(i>=0&&ix[i]==N-1)i--;if(i<0)break;int v=ix[i]+1;for(;i<m;i++)ix[i]=v;
   if((boards&1023)==0&&el()>lim){done=false;break;}}
  printf("exhaustive mode %d n=%d m=%d types=%d boards=%lld %s\n",mode,n,m,N,boards,done?"COMPLETE":"(stopped by time)");
 }else{ // random; mode3: 25-1; mode4: 25-2, both on random sub-boards
  int n0=n,m0=m;while(el()<lim){n=n0-(int)(g()%3);if(n<2)n=2;m=m0-(int)(g()%4);double p2=(g()%4)*0.2,pl=(g()%4)*0.12;auto u=[&]{return (g()>>11)*0x1p-53;};
   for(int i=0;i<m;i++){int a=g()%n;S[i]=1u<<a;T[i]=g()%n;if(u()<pl)T[i]=a;else if(u()<p2)S[i]|=1u<<(g()%n);}
   solve();boards++;U F=(1u<<m)-1;
   for(int r=0;r<200;r++){if(mode==3){U R=0,D1=0,D2=0;int bias=g()%3;for(int i=0;i<m;i++){int x=g()%(bias==0?4:bias==1?8:12);if(x==0)D1|=1u<<i;else if(x==1)D2|=1u<<i;else if(x==2&&g()%2);else R|=1u<<i;}test1(R,D1,D2);}
    else{U M=r?((U)(g()|g())&F):F;shuffle(ord,ord+n,g);test2(M,ord,r<4);}}}
  printf("random mode %d n<=%d m<=%d seed %s boards=%lld x200 sub-boards\n",mode,n0,m0,av[5],boards);}
 report(el());}
