// independent brute force for the "even block" theorem. exact values on all sub-boards.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned u32;
struct Wd{int src; int t;};           // src bitmask, target
int n,m; Wd w[20]; int val[1<<17];    // val[mask] = bitset of syllables where receiver wins
u32 from_[8];                          // words with y in src
void solve(){ for(int y=0;y<n;y++){from_[y]=0;for(int i=0;i<m;i++)if(w[i].src>>y&1)from_[y]|=1u<<i;}
  for(int M=0;M<(1<<m);M++){int v=0;for(int i=0;i<m;i++)if(M>>i&1){ if(!(val[M^(1<<i)]>>w[i].t&1)) v|=w[i].src; } val[M]=v&((1<<n)-1);} }
struct Marks{int W,L; int TW; int bigT;}; // TW: marked by theorem; 
// ctrl: 0 theorem; 1 drop odd-cycle condition; 2 ignore pair self returns; 3 accept any syllable with >=1 loop & ignore multi loop; 4 only ignore odd cycles of len>=3
void closure(int M,int&W,int&L){ bool ch=true; while(ch){ch=false; for(int y=0;y<n;y++)if(!((W|L)>>y&1)){ bool toL=false,all=true; for(u32 f=from_[y]&M;f;f&=f-1){int t=w[__builtin_ctz(f)].t; if(L>>t&1)toL=true; if(!(W>>t&1))all=false;} if(toL){W|=1<<y;ch=true;} else if(all){L|=1<<y;ch=true;} } } }
int theoremStep(int M,int W,int L,int ctrl,int&nontriv){ // returns newly W-marked set
  int R=((1<<n)-1)&~(W|L); int adj[8]={0},loops[8]={0},pself=0; 
  for(int i=0;i<m;i++)if(M>>i&1){int t=w[i].t; if(!(R>>t&1))continue; if(w[i].src==(1<<t)){loops[t]++;continue;} for(int y=0;y<n;y++)if((w[i].src&R)>>y&1){ if(y==t)pself|=1<<t; else adj[y]|=1<<t; } }
  int reach[8]; for(int y=0;y<n;y++){ if(!(R>>y&1)){reach[y]=0;continue;} int r=1<<y,p=0; while(r!=p){p=r;for(int z=0;z<n;z++)if(r>>z&1)r|=adj[z];} reach[y]=r; }
  int res=0; nontriv=0;
  for(int s=0;s<n;s++)if(R>>s&1){ bool live= ctrl==3? loops[s]>=1 : loops[s]==1; if(!live)continue; int C=0; for(int z=0;z<n;z++)if((reach[s]>>z&1)&&(reach[z]>>s&1))C|=1<<z;
    bool odd=false; for(int z=0;z<n;z++)if(C>>z&1){ if(ctrl!=3&&ctrl!=1&&loops[z]>=2)odd=true; if(ctrl!=2&&ctrl!=1&&(pself>>z&1))odd=true; }
    // odd closed walk of length>=3 in C
    int e=1<<s,o=0; while(1){int e2=e,o2=o; for(int z=0;z<n;z++){ if(e>>z&1)o2|=adj[z]&C; if(o>>z&1)e2|=adj[z]&C;} if(e2==e&&o2==o)break; e=e2;o=o2;} if(ctrl!=1&&ctrl!=4&&(e&o))odd=true;
    if(odd)continue; res|=1<<s; if(__builtin_popcount(C)>1)nontriv|=1<<s; }
  return res; }
struct St{u64 boards=0,T1=0,Tn=0,Tnt=0,Tbig=0,C2=0,badT1=0,badTn=0,badC0=0,badC2=0,c0=0; u64 persist=0,badPersist=0; u64 cor=0,corNoH=0,corNoLoop=0,corNoLoopTrail=0, corLiveOnlyBad=0;} st;
string show(int M){string r; for(int i=0;i<m;i++)if(M>>i&1){ for(int y=0;y<n;y++)if(w[i].src>>y&1)r+=char('a'+y); r+=">"; r+=char('a'+w[i].t); r+=" ";} return r;}
int printed=0;
void check(int M,int ctrl,int&Wf,int&Lf){ st.boards++; int W=0,L=0; closure(M,W,L); int v=val[M]; st.c0+=__builtin_popcount(W|L); st.badC0+=__builtin_popcount((W&~v)|(L&v)); int round=0; 
  while(1){int nt; int T=theoremStep(M,W,L,ctrl,nt); if(!T)break; round++; int bad=T&~v; if(round==1){st.T1+=__builtin_popcount(T);st.badT1+=__builtin_popcount(bad);} else {st.Tn+=__builtin_popcount(T);st.badTn+=__builtin_popcount(bad);} st.Tnt+=__builtin_popcount(nt);
    if(bad&&printed<3){printed++; printf("BAD theorem mark round %d set %x board: %s\n",round,bad,show(M).c_str());}
    W|=T; int w0=W,l0=L; closure(M,W,L); int nw=W&~w0,nl=L&~l0; st.C2+=__builtin_popcount(nw|nl); st.badC2+=__builtin_popcount((nw&~v)|(nl&v)); }
  Wf=W;Lf=L; }
// corollary: search trail s->s odd avoiding loops, all visited split by h
int hbit,S; int mode; unordered_set<u64> seen; int loopset;
bool dfs(int A,int y,int par,int M){ // A: board without h
  for(u32 f=from_[y]&A;f;f&=f-1){int i=__builtin_ctz(f); if(mode>=1&&(loopset>>i&1))continue; int A2=A^(1<<i),t=w[i].t,p=par^1; if(mode<=1&&!(((val[A2]^val[A2|(1<<hbit)])>>t)&1))continue; if(t==S&&p==1)return true; u64 k=((u64)A2<<4)|t; if(!seen.insert(k).second)continue; if(dfs(A2,t,p,M))return true;} return false; }
int cprint=0;
void corollary(int M){ loopset=0; for(int i=0;i<m;i++)if((M>>i&1)&&w[i].src==(1<<w[i].t))loopset|=1<<i; 
  for(int s=0;s<n;s++){int c=0,h=-1; bool multi=false; for(int i=0;i<m;i++)if((loopset>>i&1)&&w[i].t==s){c++;h=i;} if(c!=1||(val[M]>>s&1))continue; st.cor++; hbit=h;S=s; bool r[3]; for(mode=0;mode<3;mode++){seen.clear(); r[mode]=dfs(M^(1<<h),s,0,M);} if(!r[0])st.corNoH++; if(!r[1])st.corNoLoop++; if(!r[2])st.corNoLoopTrail++; 
    // any syllable with >=2 loops?
    for(int z=0;z<n;z++){int k=0;for(int i=0;i<m;i++)if((loopset>>i&1)&&w[i].t==z)k++; if(k>1)multi=true;}
    if(!r[1]&&!multi)st.corLiveOnlyBad++;
    static int bw=99,bt=99,bl=99; int pc=__builtin_popcount(M);
    if(!r[1]&&pc<bw){bw=pc;printf("COR no all-split loopless odd return: s=%c board: %s\n",'a'+s,show(M).c_str());}
    if(!r[1]&&!multi&&pc<bl){bl=pc;printf("COR(single loops only) no all-split loopless odd return: s=%c board: %s\n",'a'+s,show(M).c_str());}
    if(!r[2]&&pc<bt){bt=pc;printf("COR no loopless odd return trail at all: s=%c board: %s\n",'a'+s,show(M).c_str());} } }
int main(int c,char**v){ string mo=v[1]; int ctrl=atoi(v[2]); double T=atof(v[3]); u64 seed=c>4?atoll(v[4]):1; int maxm=c>5?atoi(v[5]):13; mt19937_64 g(seed); auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  auto rep=[&](u64 gen){ printf("mode=%s ctrl=%d generated=%llu boards_checked=%llu closure0=%llu bad=%llu | thm_round1=%llu bad=%llu thm_later=%llu bad=%llu (|C|>=2: %llu) | reclosure=%llu bad=%llu | persist=%llu bad=%llu | corollary L-live=%llu noPathAvoidH=%llu noPathAvoidAllLoops=%llu (with single loops only %llu) noLooplessTrail=%llu | %.1fs\n",mo.c_str(),ctrl,gen,st.boards,st.c0,st.badC0,st.T1,st.badT1,st.Tn,st.badTn,st.Tnt,st.C2,st.badC2,st.persist,st.badPersist,st.cor,st.corNoH,st.corNoLoop,st.corLiveOnlyBad,st.corNoLoopTrail,el()); };
  if(mo=="exh"){ n=atoi(v[4]); int mm=atoi(v[5]); vector<Wd> ty; for(int s=1;s<(1<<n);s++)if(__builtin_popcount(s)<=2)for(int t=0;t<n;t++)ty.push_back({s,t}); u64 gen=0; 
    for(m=1;m<=mm;m++){ vector<int> ix(m,0); while(1){ for(int i=0;i<m;i++)w[i]=ty[ix[i]]; solve(); int a,b; check((1<<m)-1,ctrl,a,b); if(c>6)corollary((1<<m)-1); gen++; int p=m-1; while(p>=0&&ix[p]==(int)ty.size()-1)p--; if(p<0)break; int q=ix[p]+1; for(;p<m;p++)ix[p]=q; if(!(gen&65535)&&el()>T){printf("TIMEOUT at m=%d\n",m);rep(gen);return 0;} } printf("m=%d done %.1fs\n",m,el()); } rep(gen); return 0; }
  u64 gen=0; while(el()<T){ gen++; n=2+g()%6; m=min(maxm,(int)(n+2+g()%(maxm-3))); double pp=(g()%4)*0.2, po=(g()%4)*0.08, pl=(g()%4)*0.12; int col=g()%(1<<n); int dup=g()%3; auto U=[&]{return (g()>>11)*0x1p-53;};
    for(int i=0;i<m;i++){ if(dup==0&&i&&U()<.25){w[i]=w[g()%i];continue;} if(U()<pl){int s=g()%n;w[i]={1<<s,s};continue;} int s=g()%n,t; int tries=0; do t=g()%n; while(((col>>s^col>>t)&1)==0&&U()>po&&tries++<30); int src=1<<s; if(U()<pp){int s2,k=0; do s2=g()%n; while((((col>>s^col>>s2)&1)&&U()>po&&k++<30)); src|=1<<s2;} w[i]={src,t}; }
    solve(); int full=(1<<m)-1; int cnt= mo=="all"? full+1 : 40; for(int q=0;q<cnt;q++){ int M= mo=="all"?q:(q==0?full:(int)(g()&full)|(q%3==0?(int)(g()&full):0)); int W,L; check(M,ctrl,W,L); if(mo=="cor")corollary(M);
      if(mo=="persist"&&ctrl==0){ // remove random words that have an unmarked source, sequentially along a walk from unmarked syllable staying in unmarked; and also arbitrary subsets of words having an unmarked source
        int unm=((1<<n)-1)&~(W|L); int rem=0; for(int i=0;i<m;i++)if((M>>i&1)&&(w[i].src&unm)&&(g()&1))rem|=1<<i; int M2=M&~rem; st.persist+=__builtin_popcount(W|L); int W2,L2; auto sv=st; check(M2,0,W2,L2); st=sv; st.badPersist+=__builtin_popcount((W&~W2)|(L&~L2)); if((unm|0)&&0)puts(""); } } }
  rep(gen); }
