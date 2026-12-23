// rel.cpp — '봐주기 판' 풀이기(글자 64개 이하). B가 이김을 보이려는 판이다.
//  A가 쓴 단어: A는 다시 써도 된다(유리하게 봐줌), B는 못 쓴다.  B가 쓴 단어: 둘 다 못 쓴다.  B는 허용 단어(VB)만 쓴다.
//  봐주기 판에서 B가 이기면 진짜 판에서도 B가 이긴다. 못 이겨도 진짜 판에 대해서는 아무 말도 하지 않는다.
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64; typedef uint32_t u32; const u32 INF=1u<<30;
static u64 sm(u64 x){ x+=0x9E3779B97F4A7C15ull; x=(x^(x>>30))*0xBF58476D1CE4E5B9ull; x=(x^(x>>27))*0x94D049BB133111EBull; return x^(x>>31); }
int S,E; u64 src[2048]; int to[2048],ca[2048],cb[2048],c0[2048],vb[2048],xa[2048]; vector<int> outE[64]; u64 MA[64],MB[64],TA[64],TB[64]; int na[64][64],nb[64][64]; u64 ALL; double tend; bool stopf; u64 nodes=0,evals=0;
static double now(){ timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+t.tv_nsec*1e-9; }
#define FB(x,b) for(u64 _v=(b);_v;_v&=_v-1) for(int x=__builtin_ctzll(_v),_o=1;_o;_o=0)
inline void setA(int g,int d){ int o=ca[g]; ca[g]+=d; if((o>0)==(ca[g]>0)) return; int t=to[g]; FB(s,src[g]) if(d<0){ if(--na[s][t]==0){ MA[s]&=~(1ull<<t); TA[t]&=~(1ull<<s); } } else if(na[s][t]++==0){ MA[s]|=1ull<<t; TA[t]|=1ull<<s; } }
inline void setB(int g,int d){ int o=cb[g]; cb[g]+=d; if((o>0)==(cb[g]>0)) return; int t=to[g]; FB(s,src[g]) if(d<0){ if(--nb[s][t]==0){ MB[s]&=~(1ull<<t); TB[t]&=~(1ull<<s); } } else if(nb[s][t]++==0){ MB[s]|=1ull<<t; TB[t]|=1ull<<s; } }
// B가 이기는 상수: LA = A가 받으면 A가 지는 글자, WB = B가 받으면 B가 이기는 글자
struct Cl{ u64 LA,WB,LB,WA; };
inline void clo(Cl&c){ u64 W=0,L=0,q=0; FB(s,ALL) if(!MA[s]) q|=1ull<<s; L=q; while(q){ int d=__builtin_ctzll(q); q&=q-1; u64 n=TB[d]&~W; W|=n; u64 pr=0; FB(s,n) pr|=TA[s]; pr&=~L; FB(s,pr) if(!(MA[s]&~W)){ L|=1ull<<s; q|=1ull<<s; } } c.LA=L; c.WB=W;
  // B에게 낼 단어가 하나도 없는 글자만 '확실한 B 패'로 쓴다(뒤에도 그대로 유지되는 사실). 그리로 보낼 수 있으면 그 자리에서 A 승.
  W=0;L=0; FB(s,ALL) if(!MB[s]) L|=1ull<<s; FB(s,L) W|=TA[s]; c.LB=L; c.WA=W; }
struct Ent{ u64 k; u32 p,d; }; vector<Ent> T; u64 Tm,tn=0; Ent* tg(u64 k){ for(u64 i=k&Tm;;i=(i+1)&Tm){ if(T[i].k==k) return &T[i]; if(!T[i].k) return nullptr; } } void tput(u64 k,u32 p,u32 d){ for(u64 i=k&Tm;;i=(i+1)&Tm){ if(T[i].k==k){ T[i].p=p;T[i].d=d; return; } if(!T[i].k){ if(tn*10>T.size()*8){ stopf=true; return; } T[i]={k,p,d}; tn++; return; } } }
void clearT(size_t n){ T.assign(n,{0,0,0}); Tm=n-1; tn=0; }
// 열쇠: 닿을 수 있는 (글자,차례)에서 남은 것만. A차례 글자의 단어는 ca>0 여부, B차례 글자의 단어는 cb 수(최대 7)
u64 key(int y,bool bt,const Cl&c){ u64 RA=0,RB=0,qa=0,qb=0; if(bt) RB=qb=1ull<<y; else RA=qa=1ull<<y; while(qa|qb){ if(qa){ int s=__builtin_ctzll(qa); qa&=qa-1; u64 n=MA[s]&~c.WB&~c.LB&~RB; RB|=n; qb|=n; } else { int s=__builtin_ctzll(qb); qb&=qb-1; u64 n=MB[s]&~c.LA&~RA; RA|=n; qa|=n; } }
  u64 k=sm(y*2+bt+7777); FB(s,RA) for(int g:outE[s]) if(ca[g]>0&&!(c.WB>>to[g]&1)) k^=sm(g*64+s+1000003ull*((vb[g]||xa[g])?min(ca[g],15):1)); FB(s,RB) for(int g:outE[s]) if(cb[g]>0) k^=sm(g*64+s+2000003ull*min(cb[g],15)+5); return k; }
// 상태 값: B 승의 증명수 p, 반증수 d
int stat(int y,bool bt,u64&k,int&mob){ evals++; Cl c; clo(c); if(bt){ if(c.WB>>y&1) return 1; if(c.LB>>y&1) return 0; mob=__builtin_popcountll(MB[y]&~c.WA); } else { if(c.LA>>y&1) return 1; if(c.WA>>y&1) return 0; mob=__builtin_popcountll(MA[y]&~c.WB); } k=key(y,bt,c); return -1; }
struct Ch{ int g; u64 k; u32 p,d; }; int LOOPP=1;
inline void doo(int g,bool bt){ if(bt){ setA(g,-1); if(cb[g]>ca[g]) setB(g,-1); else if(vb[g]) setB(g,-1); } else { if(xa[g]) setA(g,-1); if(vb[g]) setB(g,-1); } }
inline void und(int g,bool bt){ if(bt||xa[g]) setA(g,1); if(vb[g]) setB(g,1); }
void mid(int y,bool bt,u64 K,u32 tp,u32 td,u32&rp,u32&rd){ nodes++; if((nodes&255)==0&&now()>tend) stopf=true; vector<Ch> c; bool AND=!bt; Cl cc; clo(cc);
  for(int g:outE[y]){ if(bt?cb[g]<=0:ca[g]<=0) continue; Ch x{g,0,1,1}; doo(g,bt); int mob=1; int v=stat(to[g],!bt,x.k,mob); und(g,bt); if(v==1){ if(!AND){ rp=0; rd=INF; tput(K,rp,rd); return; } continue; } if(v==0){ if(AND){ rp=INF; rd=0; tput(K,rp,rd); return; } continue; }
    Ent*e=tg(x.k); if(e){ x.p=e->p; x.d=e->d; } else if(bt){ x.p=max(1,mob); x.d=1; } else { x.p=1; x.d=max(1,mob); } bool dup=false; for(auto&q:c) if(q.k==x.k){dup=true;break;} if(!dup) c.push_back(x); }
  while(true){ size_t j=0; bool fin=false; for(auto&x:c){ u32 a=AND?x.d:x.p,b=AND?x.p:x.d; if(a==0) fin=true; if(b>0||a==0) c[j++]=x; } c.resize(j); if(fin){ rp=AND?INF:0; rd=AND?0:INF; tput(K,rp,rd); return; } if(c.empty()){ rp=AND?0:INF; rd=AND?INF:0; tput(K,rp,rd); return; }
    u32 b1=INF,b2=INF; u64 sum=0; int bi=0; for(size_t i=0;i<c.size();i++){ u32 a=AND?c[i].d:c[i].p,b=AND?c[i].p:c[i].d; if(a<b1){b2=b1;b1=a;bi=i;} else b2=min(b2,a); sum+=b; } u32 s1=min<u64>(sum,INF-1); b1=min(b1,INF-1); u32 P=AND?s1:b1,D=AND?b1:s1; if(P>=tp||D>=td||stopf){ rp=P;rd=D; tput(K,P,D); return; }
    u32 t1=AND?td:tp,t2=AND?tp:td; u32 xa=min<u32>(t1,b2>=INF?INF:b2+b2/4+1); Ch&x=c[bi]; u32 xb=t2>=INF?INF:min<u64>(INF,(u64)t2-s1+(AND?x.p:x.d)); u32 a,b; doo(x.g,bt); mid(to[x.g],!bt,x.k,AND?xb:xa,AND?xa:xb,a,b); und(x.g,bt); x.p=a;x.d=b; for(size_t i=0;i<c.size();i++) if((int)i!=bi){ Ent*e=tg(c[i].k); if(e){ c[i].p=e->p;c[i].d=e->d; } } } }
int solve(int y,bool bt,double secs){ tend=now()+secs; stopf=false; nodes=evals=0; u64 k; int m; int v=stat(y,bt,k,m); if(v>=0) return v; u32 p,d; mid(y,bt,k,INF,INF,p,d); return p==0?1:d==0?0:-1; }
void setup(){ for(int s=0;s<64;s++){ outE[s].clear(); MA[s]=MB[s]=TA[s]=TB[s]=0; for(int t=0;t<64;t++) na[s][t]=nb[s][t]=0; } for(int g=0;g<E;g++){ ca[g]=cb[g]=0; FB(s,src[g]) outE[s].push_back(g); setA(g,c0[g]); if(vb[g]) setB(g,c0[g]); } ALL=S==64?~0ull:(1ull<<S)-1; }
int main(int a,char**v){
  if(string(v[1])=="test"){ mt19937 R(atoi(v[2])); double end=now()+atof(v[3]); long n=0,bad=0,yes=0,real=0; vector<int8_t> mem; while(now()<end){ S=3+R()%4; E=0; for(int s=0;s<S;s++) if(R()%2){ src[E]=1ull<<s; to[E]=s; c0[E++]=1; } int ex=4+R()%8; for(int i=0;i<ex;i++){ int x=R()%S,y=R()%S; if(x==y&&R()%4) continue; u64 m=1ull<<x; if(R()%5==0) m|=1ull<<(R()%S); bool f=false; for(int g=0;g<E;g++) if(src[g]==m&&to[g]==y){ c0[g]++; f=true; break; } if(!f){ src[E]=m; to[E]=y; c0[E++]=1; } } int q=R()%3; for(int g=0;g<E;g++) vb[g]=q?R()%4!=0:1, xa[g]=R()%2;
      setup(); clearT(1<<14); vector<int> gs; for(int g=0;g<E;g++) for(int i=0;i<c0[g];i++) gs.push_back(g); int K=gs.size(); if(K>15) continue; mem.assign((size_t)S<<K,-1); function<bool(int,int)> f=[&](int y,int m)->bool{ int8_t&r=mem[((size_t)y<<K)|m]; if(r>=0) return r; r=0; for(int i=0;i<K;i++) if(m>>i&1&&src[gs[i]]>>y&1&&!f(to[gs[i]],m&~(1<<i))){ r=1; break; } return r; };
      for(int y=0;y<S;y++) for(int bt=0;bt<2;bt++){ int r=solve(y,bt,5); bool w=f(y,(1<<K)-1); bool bw=bt?w:!w; n++; real+=bw; if(r==1){ yes++; bad+=!bw; } } } printf("대조 %ld건: B가 진짜 이김 %ld, 봐주기 판도 이김 %ld, 그중 틀림 %ld\n",n,real,yes,bad); return 0; }
  size_t tb=1ull<<atoi(v[1]); if(scanf("%d %d",&S,&E)!=2) return 1; for(int g=0;g<E;g++){ int k; scanf("%d",&k); src[g]=0; while(k--){ int s; scanf("%d",&s); src[g]|=1ull<<s; } scanf("%d %d %d %d",&to[g],&c0[g],&vb[g],&xa[g]); } setup(); clearT(tb); double secs; int y,bt,np; while(scanf("%lf %d %d %d",&secs,&y,&bt,&np)==4){ vector<int> pr(np); for(int&x:pr){ scanf("%d",&x); setA(x,-1); if(vb[x]) setB(x,-1); } double t0=now(); if(tn>T.size()/2) clearT(tb); int r=solve(y,bt,secs); printf("%s %.2f초 평가 %.2fM 마디 %.2fM 표 %.2fM\n",r<0?"?":r?"B승":"못함",now()-t0,evals/1e6,nodes/1e6,tn/1e6); fflush(stdout); for(int x:pr){ setA(x,1); if(vb[x]) setB(x,1); } } }
