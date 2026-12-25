// 훔치기 보조정리 무작위 시험. val[mask] = 받으면 이기는 글자 비트.
#include <bits/stdc++.h>
using namespace std; typedef unsigned int u32; typedef unsigned long long u64;
static mt19937_64 rng; static int rnd(int n){return rng()%n;}
int n,m; u32 src[24]; int en[24]; static uint16_t val[1<<20], rc[1<<20];
void solve(){ val[0]=0; for(u32 M=1;M<(1u<<m);M++){u32 v=0; for(u32 k=M;k;k&=k-1){int w=__builtin_ctz(k); if(!(val[M^(1u<<w)]>>en[w]&1)) v|=src[w];} val[M]=v;} }
inline bool V(int s,u32 M){return val[M]>>s&1;}
map<string,u64> C;
#define INC(k) C[k]++
// 도달: (y,Q0)에서 Q0 단어만으로. stop 글자들에서는 멈춘다(지나지 않음). thr=지나가도 되는가
void reach(int y,u32 Q0,u32 stop){ // rc는 Q0의 부분집합만 채운다
  u32 S=Q0; while(1){rc[S]=0; if(!S)break; S=(S-1)&Q0;} rc[Q0]|=1u<<y; }
template<class F> void walk(u32 Q0,u32 stop,F f){ u32 S=Q0; while(1){ u32 r=rc[S]; if(r){ f(S,r); u32 g=r&~stop; if(g) for(u32 k=S;k;k&=k-1){int w=__builtin_ctz(k); if(src[w]&g) rc[S^(1u<<w)]|=1u<<en[w];} } if(!S)break; S=(S-1)&Q0; } }
u32 into(u32 X,u32 S){u32 r=0; for(u32 k=S;k;k&=k-1){int w=__builtin_ctz(k); if(X>>en[w]&1) r|=src[w];} return r;}
void dump(const char*t,u32 R){ printf("예 %s: n=%d R=",t,n); for(int w=0;w<m;w++) if(R>>w&1){printf(" %d:{",w); for(int s=0;s<n;s++) if(src[w]>>s&1) printf("%d",s); printf("}->%d",en[w]);} puts(""); }
map<string,int> dumped; void D1(const char*t,u32 R){ if(dumped[t]++<2) dump(t,R); }
// 두음: 절반의 판에서 글자 n-1은 글자 n-2의 단어도 낼 수 있다
void rand_words(int from,int protect,bool conv,int hot,double phot){ // from..m-1 무작위
  for(int w=from;w<m;w++){ int s; do s=rnd(n); while(protect>>s&1); src[w]=1u<<s; if(conv&&s==n-2) src[w]|=1u<<(n-1); en[w]=(rng()%1000<phot*1000)?hot:rnd(n);} }
void testA(bool multi){ // 글자 0=x, 1=y. 단어0 = 고리, 단어1 = p
  n=5+rnd(4); m=10+rnd(7); if(m>14&&rnd(3)) m-=3; bool conv=rnd(2); src[0]=1;en[0]=0;src[1]=1;en[1]=1; rand_words(2,multi?0:1,conv,0,0.15);
  for(int w=2;w<m;w++) if((src[w]&1)&&en[w]==0) en[w]=1+rnd(n-1); // x의 고리는 하나
  solve(); string T=multi?"가2(나감 여럿) ":"가1(나감 하나) "; INC(T+"판");
  // 모든 R에서: x=L => 어떤 나감 w에서 v1=W, v0=L (정확한 식)
  u32 full=(1u<<m)-1; u64 st=0,viol=0,iff=0; for(u32 R=1;R<=full;R+=2){ bool L=!V(0,R); bool dif=false,p0=false; for(u32 k=R&~1u;k;k&=k-1){int w=__builtin_ctz(k); if(src[w]&1){ bool v1=V(en[w],R^(1u<<w)), v0=V(en[w],R^(1u<<w)^1u); if(v1&&!v0) dif=true; if(!v1)p0=true; } } st++; if(L&&!dif) viol++; if(!multi && L!=dif) iff++; if(L)C[T+"R 가운데 x=L"]++; }
  C[T+"정확식 상태"]+=st; C[T+"정확식 어긋남"]+=viol; if(!multi) C[T+"정확식(동치) 어긋남"]+=iff;
  for(int rep=0;rep<2;rep++){ u32 R=full; if(rep){ R=(rng()&full)|3u; if(__builtin_popcount(R)<8) R=full&~(1u<<(2+rnd(m-2))); }
    bool L=!V(0,R); bool w1all=true,w1odd=true,w1even=true,w0all=true,w0odd=true,ret=false,strat=true;
    u32 stop=multi?0:1u;
    for(u32 k=R&~1u;k;k&=k-1){int w=__builtin_ctz(k); if(!(src[w]&1))continue; u32 Q0=R^(1u<<w)^1u; int c0=__builtin_popcount(Q0); reach(en[w],Q0,stop);
      walk(Q0,stop,[&](u32 S,u32 r){ u32 t=r&into(1,S)&~1u; if(!t)return; ret=true; bool odd=(c0-__builtin_popcount(S))&1; u32 b1=t&~val[S|1], b0=t&~val[S]; if(b1){w1all=false; if(odd)w1odd=false; else w1even=false;} if(b0){w0all=false; if(odd)w0odd=false;} });
      // 전략 제한: A는 세계1에서 이기는 수만, B는 세계0에서 이기는 수만 -> 이 길에서 x가 A에게 오는가 (v1=W,v0=L에서 출발할 때만)
      if(V(en[w],Q0|1u)&&!V(en[w],Q0)){ strat=false; }
    }
    INC(T+"시험"); if(L){INC(T+"x=L (조건 없는 주장의 반례)"); D1((T+"반례").c_str(),R);} if(!ret)INC(T+"되돌아옴 불가");
    auto chk=[&](bool c,const string&nm){ if(c){INC(T+"조건 "+nm+" 성립"); if(ret)INC(T+"조건 "+nm+" 성립·되돌아옴 가능"); if(L){INC(T+"조건 "+nm+" 어긋남"); if(nm[0]=='!')D1((T+nm).c_str(),R);} } };
    chk(!ret,"되돌아옴 불가"); chk(w1all&&w0all,"두 세계 모두 W"); chk(w1all,"세계1 W(모든 차례)"); chk(w1odd,"세계1 W(B차례만)"); chk(w1even,"!세계1 W(A차례만)"); chk(w0all,"!세계0 W(모든 차례)"); chk(strat,"P(모든 나감)");
  } }
// 사슬 정리: v1(y)=W, v0(y)=L이면 A의 어떤 세계1 필승수와 B의 어떤 세계0 필승수를 맞붙여도 B가 A에게 x를 준다.
void testChain(){ n=5+rnd(4); m=10+rnd(5); bool conv=rnd(2); src[0]=1;en[0]=0; rand_words(1,0,conv,0,0.2); for(int w=1;w<m;w++) if((src[w]&1)&&en[w]==0) en[w]=1+rnd(n-1); solve(); u32 full=(1u<<m)-1; INC("사슬 판");
  for(int y=1;y<n;y++){ u32 Q=full&~1u; if(!(V(y,Q|1)&&!V(y,Q)))continue; INC("사슬 어긋난 시작"); for(int rep=0;rep<4;rep++){ int s=y; u32 S=Q; int turn=0; bool ok=false; while(1){ if(turn==0&&s==0&&V(0,S|1)&&!V(0,S)){ok=true;break;} vector<int> g; for(u32 k=S;k;k&=k-1){int w=__builtin_ctz(k); if(!(src[w]>>s&1))continue; u32 S2=S^(1u<<w); if(turn==0? !V(en[w],S2|1): !V(en[w],S2)) g.push_back(w);} if(g.empty()) break; int w=g[rnd(g.size())]; S^=1u<<w; s=en[w]; turn^=1; } INC("사슬 놀이"); if(!ok) INC("사슬 어긋남"); } } }
// 고리 c개: 나감 하나, x로 가는 글자들이 모든 세계에서 W면 c홀수 -> W, c짝수 -> W iff v(y)=L
void testK(){ n=5+rnd(3); m=10+rnd(5); int c=1+rnd(4); for(int i=0;i<c;i++){src[i]=1;en[i]=0;} src[c]=1;en[c]=1; rand_words(c+1,1,rnd(2),0,0.12); solve(); u32 full=(1u<<m)-1, LP=(1u<<c)-1; u32 Q0=full&~LP&~(1u<<c); bool ok=true,ret=false; reach(1,Q0,1); walk(Q0,1,[&](u32 S,u32 r){u32 t=r&into(1,S)&~1u; if(!t)return; ret=true; for(int j=0;j<=c;j++) if(t&~val[S|((1u<<j)-1)]) ok=false;}); INC("고리c 판"); if(!ok)return; INC("고리c 조건 성립"); if(ret)INC("고리c 조건 성립·되돌아옴 가능"); bool a=V(1,Q0); for(int j=0;j<=c;j++) if(V(1,Q0|((1u<<j)-1))!=a) INC("고리c 무관성 어긋남"); if(V(0,full)!=(!a||c%2)) INC("고리c 결론 어긋남"); }
// 넘기기 꼴(두음): x가 y0의 모든 단어를 낼 수 있음. l: x->x' , out[x']⊆out[x]. x=L이면 어떤 w∈out[x']에서 v1(end)=W,v0(end)=L
void testPass(){ n=5+rnd(4); m=10+rnd(6); // 0=락,1=낙 : 1의 단어는 0도 낸다
  for(int w=0;w<m;w++){int s=rnd(3)?rnd(n):rnd(2); src[w]=1u<<s; if(s==1)src[w]|=1; en[w]=rnd(n);} int k=1+rnd(3); for(int w=0;w<k;w++){int q=rnd(4); src[w]=(q==0)?1:3; en[w]=(q==1)?1:0;} // 락막락(0->0), 낙낙(->1), 낙락·낙막락(->0)
  solve(); INC("넘기기 판"); u32 full=(1u<<m)-1; for(u32 R=1;R<=full;R++) for(int x=0;x<2;x++){ if(V(x,R))continue; for(u32 q=R;q;q&=q-1){int l=__builtin_ctz(q); int x2=en[l]; if(!(src[l]>>x&1)||x2>1||(x==1&&x2==0))continue; bool f=false; for(u32 z=R^(1u<<l);z;z&=z-1){int w=__builtin_ctz(z); if(!(src[w]>>x2&1))continue; if(V(en[w],R^(1u<<w))&&!V(en[w],R^(1u<<w)^(1u<<l))){f=true;break;}} C["넘기기 상태"]++; if(!f) INC("넘기기 어긋남"); } } }
// 몽 꼴: 0=x(몽),1=u(춤),2=y(락). 단어 0..j-1 = a(0->2), j=b(0->1), j+1=c(1->2). u는 다른 단어 없음(또는 진 단어).
void testM(){ n=5+rnd(4); m=11+rnd(6); int j=1+rnd(3); for(int i=0;i<j;i++){src[i]=1;en[i]=2;} int b=j,c=j+1; src[b]=1;en[b]=1;src[c]=2;en[c]=2; bool uo=rnd(3)==0; rand_words(j+2,uo?0:3,rnd(2),rnd(2),0.15); solve(); u32 full=(1u<<m)-1; INC("몽 판"); 
  for(int rep=0;rep<2;rep++){ u32 R=full; if(rep) R=(rng()&full)|1u|(1u<<b)|(1u<<c); bool uok=true; for(u32 k=R;k;k&=k-1){int w=__builtin_ctz(k); if(w!=c&&(src[w]&2)&&!V(en[w],R^(1u<<b)^(1u<<w))) uok=false;} if(!uok)continue; INC("몽 시험"); bool L=!V(0,R); u32 A1=(1u<<b)|(1u<<c),A0=1u; bool P=!(V(2,R^A0)&&!V(2,R^A1)); if(L){INC("몽 x=L (조건 없는 주장의 반례)"); D1("몽 반례",R); if(P)INC("몽 정확식 어긋남");}
    if(P&&L) INC("몽 P인데 L"); u32 Q0=R&~A1&~A0; int jr=__builtin_popcount(R&((1u<<j)-1)); 
    // 조건 (i) B차례 t: v1(t)=W ; (ii) A차례 t: v0(t)=W
    bool i1=true,i2=true,ret=false; int c0=__builtin_popcount(Q0); reach(2,Q0,0); walk(Q0,0,[&](u32 S,u32 r){u32 t=r&into(3,S); if(!t)return; ret=true; bool odd=(c0-__builtin_popcount(S))&1; if(odd){if(t&~val[S|A1])i1=false;} else if(t&~val[S|A0])i2=false;});
    if(!ret){INC("몽 되돌아옴 불가"); if(L)INC("몽 되돌아옴 불가 어긋남");} if(i1&&i2){INC("몽 조건(i)(ii) 성립"); if(ret)INC("몽 조건(i)(ii) 성립·되돌아옴 가능"); if(!P||L)INC("몽 조건(i)(ii) 어긋남");}
    {bool j1=true,j2=true,rt=false; reach(2,Q0,3); walk(Q0,3,[&](u32 S,u32 r){u32 t=r&~3u&into(3,S); if(!t)return; rt=true; bool odd=(c0-__builtin_popcount(S))&1; if(odd){if(t&~val[S|A1])j1=false;} else if(t&~val[S|A0])j2=false;}); if(j1&&j2){INC("몽 조건(i)(ii)-처음 되돌아올 때까지만 성립"); if(rt)INC("몽 조건(i)(ii)-처음 되돌아올 때까지만 성립·되돌아옴 가능"); if(!P||L)INC("몽 조건(i)(ii)-처음 되돌아올 때까지만 어긋남");}}
    int zin=0; for(u32 k=Q0;k;k&=k-1) if(en[__builtin_ctz(k)]==0) zin++; if(i1&&zin<jr){INC("몽 조건(i)+들어오는 수<a수 성립"); if(ret)INC("몽 조건(i)+들어오는 수<a수 성립·되돌아옴 가능"); if(!P||L)INC("몽 조건(i)+들어오는 수<a수 어긋남");} if(i1&&L){INC("몽 조건(i)만으로는 반례");D1("몽 (i)만",R);} }
}

// ---- 상자 규칙 시험: 상자 = {R : K⊆R}. 단어0=고리. F1[S]= S를 품는(단어0 여부는 그대로) 모든 집합에서 W인 글자, F0 = L인 글자
static uint16_t F1[1<<20],F0[1<<20];
void testB(){ n=5+rnd(4); m=10+rnd(5); bool conv=rnd(2); src[0]=1;en[0]=0; rand_words(1,0,conv,0,0.12); for(int w=1;w<m;w++) if((src[w]&1)&&en[w]==0) en[w]=1+rnd(n-1); if(rnd(2)) for(int w=2;w<m;w++) if(src[w]&1){ src[w]=2; } solve(); u32 full=(1u<<m)-1, al=(1u<<n)-1; for(u32 M=0;M<=full;M++){F1[M]=val[M]; F0[M]=~val[M]&al;} for(int b=1;b<m;b++) for(u32 M=0;M<=full;M++) if(!(M>>b&1)){F1[M]&=F1[M|1u<<b]; F0[M]&=F0[M|1u<<b];}
  INC("상자규칙 판"); for(int rep=0;rep<12;rep++){ u32 K=(rng()|(rnd(2)?rng():0))&full|1u; u32 X=0; // K: 남아 있음이 보장된 단어
    INC("상자규칙 상자"); // 고정점: mv=움직이는 글자(인증 없이 지나가는 글자), LA/LB
    u32 mv=0; bool fail=false,usedT=false,anyZ=false; while(1){ u32 used=0; for(int w=1;w<m;w++) if(src[w]&(mv|1u)) used|=1u<<w; /* x에서 나가는 단어도 쓰일 수 있음 */ u32 Kc=K&~used; u32 mv2=mv,LA=0,LB=0; vector<pair<int,int>> st; fail=false; usedT=false; anyZ=false;
      // 세계1에서 W/L: F1[Kc|1], F0[Kc|1]; 세계0: F1[Kc&~1], F0[Kc&~1]
      u32 A_ok=F0[Kc|1u]|F1[Kc&~1u], B_ok=F1[Kc|1u]|F0[Kc&~1u]; auto pA=[&](int e){ if(A_ok>>e&1)return; if(e==0){fail=true;return;} if(!(LA>>e&1)){LA|=1u<<e; st.push_back({e,0});} }; auto pB=[&](int e){ if(B_ok>>e&1)return; if(!(LB>>e&1)){LB|=1u<<e; st.push_back({e,1});} };
      for(int w=1;w<m;w++) if(src[w]&1) pA(en[w]);
      while(!st.empty()&&!fail){ auto [s,t]=st.back(); st.pop_back(); mv2|=1u<<s; for(int w=1;w<m;w++) if(src[w]>>s&1){ if(t==0) pB(en[w]); else { if(en[w]==0){ anyZ=true; /* z가 남아 있을 때만: 인증 조건에 z를 더할 수 있다 */ u32 Kz=Kc|1u<<w; if((F1[Kz|1u]>>s&1)||(F0[Kz&~1u]>>s&1)){usedT=true;continue;} fail=true;break;} pA(en[w]); } } }
      if(fail)break; if((mv2|mv)==mv)break; mv|=mv2; }
    bool truth=F1[K]&1; if(truth)INC("상자규칙 정말 W인 상자"); if(!fail){ INC("상자규칙 통과"); if(mv)INC("상자규칙 통과·인증만으로는 안 끝남"); if(usedT)INC("상자규칙 통과·되돌아오는 글자를 z 조건으로 인증"); if(!truth){INC("상자규칙 어긋남"); D1("상자규칙",K);} } } }
// ---- 둑 꼴
void testD(){ // 0둑 1슨 2몽 3춤 4꾼 5꽝 6락 7못
  bool mot=rnd(3)==0; n=mot?8:7; vector<array<int,2>> f={{0,1},{1,2},{0,5},{2,6},{2,3},{3,6},{3,4},{4,0}}; if(mot){f.push_back({3,7});f.push_back({7,0});} int k0=f.size(); if(rnd(2))f.push_back({2,6}); if(rnd(2))f.push_back({4,0}); if(rnd(2))f.push_back({2,4}); if(rnd(2))f.push_back({5,5}); int ex=rnd(3); int n0=n; n+=ex; int fx=f.size(); for(int i=0;i<fx;i++){src[i]=1u<<f[i][0];en[i]=f[i][1];} m=fx+5+rnd(4); if(m>18)m=18; u32 prot=1|2|8|16|128; if(!mot)prot=1|2|8|16; for(int w=fx;w<m;w++){int s; do s=rnd(n); while(prot>>s&1); src[w]=1u<<s; en[w]=rnd(n); if(rnd(8)==0) en[w]=0;} solve(); INC("둑 판"); u32 full=(1u<<m)-1; const u32 sD=1,sM=2,dk=4,a0=8,b=16,c=32,cg=64,gd=128,ca=256,md=512;
  for(int rep=0;rep<4;rep++){ u32 R=full; if(rep){ R=(rng()|rng())&full; R|=sD|sM|b|gd|(mot?md:0); if(rnd(3))R|=dk; } u32 as=0,gs=0; for(int w=0;w<m;w++) if(R>>w&1){ if((src[w]&4)&&en[w]==6)as|=1u<<w; if((src[w]&16)&&en[w]==0)gs|=1u<<w; } if(!as||((R&cg)&&!gs))continue; u32 a=as&-as, g=gs&-gs; bool L=!V(0,R); INC("둑 시험"); if(L){INC("둑 둑=L (조건 없는 주장의 반례)"); D1("둑 반례",R);} u32 B=R&~(sD|sM);
    auto Pf=[&](int y,u32 w1,u32 w0){return !(V(y,w1)&&!V(y,w0));}; bool P1=!(R&c)||Pf(6,B&~a,B&~b&~c); bool hasK=R&dk; bool P2=!hasK||!(R&cg)||Pf(5,R&~dk,B&~dk&~b&~cg&~g); bool P3=!hasK||!mot||!(R&ca)||Pf(5,R&~dk,B&~dk&~b&~ca&~md); if(P1&&P2&&P3){INC("둑 P1P2P3 성립"); if(L)INC("둑 P1P2P3 어긋남");}
    // 되돌아옴 조건
    bool any=false; auto cond=[&](int y,u32 w1,u32 w0){ u32 Q0=w1&w0; u32 X=0; for(u32 k=(w1|w0)&~Q0;k;k&=k-1)X|=src[__builtin_ctz(k)]; if(X>>y&1)return Pf(y,w1,w0); u32 e1=w1&~Q0,e0=w0&~Q0; int c0=__builtin_popcount(Q0); bool ok=true; reach(y,Q0,X); walk(Q0,X,[&](u32 S,u32 r){u32 t=r&~X&into(X,S); if(!t)return; any=true; bool odd=(c0-__builtin_popcount(S))&1; if(odd? (t&~val[S|e1]):(t&~val[S|e0])) ok=false;}); if(ok&&!Pf(y,w1,w0))INC("둑 T조건->P 어긋남"); return ok; };
    bool ok=true; if(R&c) ok=ok&&cond(6,B&~a,B&~b&~c); if(ok&&hasK&&(R&cg)) ok=cond(5,R&~dk,B&~dk&~b&~cg&~g); if(ok&&hasK&&mot&&(R&ca)) ok=cond(5,R&~dk,B&~dk&~b&~ca&~md); if(ok){INC("둑 T조건 성립"); if(any)INC("둑 T조건 성립·되돌아옴 가능"); if(L)INC("둑 T조건 어긋남");} } }
void testL(){ n=5+rnd(3); m=2*n+rnd(5)+1; if(m>16)m=16; for(int i=0;i<n;i++){src[i]=1u<<i;en[i]=i;} rand_words(n,0,false,0,0.0); for(int w=n;w<m;w++) if(src[w]&(1u<<en[w])) en[w]=(en[w]+1)%n; solve(); INC("모두고리 판"); if(val[(1u<<m)-1]!=(1u<<n)-1){INC("모두고리 L인 글자 있음"); D1("모두고리",(1u<<m)-1);} }
// 겹친 훔치기: x에 고리 l과 (a | b,c)가 다 있고, x로 가는 다른 단어가 r개, u로 가는 다른 단어 없음
void testN(){ int r=rnd(4); bool hl=rnd(4)!=0, ha=rnd(4)!=0; n=5+rnd(4); vector<array<int,2>> f; if(hl)f.push_back({0,0}); if(ha){f.push_back({0,2});f.push_back({0,1});f.push_back({1,2});} int k=f.size(); m=10+rnd(6); if(m<k+r+3)m=k+r+3; for(int i=0;i<k;i++){src[i]=1u<<f[i][0];en[i]=f[i][1];} bool conv=rnd(2); for(int w=k;w<m;w++){ int s; do s=rnd(n); while(s==1||(w<k+r&&s==0)); src[w]=1u<<s; if(conv&&s==n-2&&n>=5)src[w]|=1u<<(n-1); en[w]=w<k+r?0:2+rnd(n-2);} solve(); string t=string("겹침 ")+(hl?"고리있음 ":"고리없음 ")+(ha?"주기받기있음 ":"주기받기없음 ")+"들어오는단어"+to_string(r); INC(t+" 판"); if(!val[(1u<<m)-1]||!V(0,(1u<<m)-1)){INC(t+" x=L"); if(hl&&ha)D1(t.c_str(),(1u<<m)-1);} }
// 세기 정리: 겹치지 않는 깨끗한 짝 q개(x->u_i, u_i의 답 1~2개, 각각의 곧장 단어), 제자리 단어 e개(0/1), 들어오는 단어 r개
void testU(){ int q=rnd(3), e=rnd(2), r=rnd(4); n=1+q+4+rnd(2); if(n>8)n=8; int fr=n-1-q; vector<array<int,2>> f; if(e)f.push_back({0,0}); for(int i=1;i<=q;i++){ f.push_back({0,i}); int k=1+(rnd(3)==0); int y0=-1; for(int j=0;j<k;j++){int y; do y=1+q+rnd(fr); while(y==y0); y0=y; f.push_back({i,y}); f.push_back({0,y});} } int k=f.size(); m=10+rnd(7); if(m<k+r+3)m=k+r+3; if(m>17)return; for(int i=0;i<k;i++){src[i]=1u<<f[i][0];en[i]=f[i][1];} bool conv=rnd(2); for(int w=k;w<m;w++){ int s; do s=rnd(n); while((s>=1&&s<=q)||(w<k+r&&s==0)); src[w]=1u<<s; if(conv&&s==n-2)src[w]|=1u<<(n-1); en[w]=w<k+r?0:1+q+rnd(fr);} solve(); int cap=q-1+e; string t="세기 r-(q-1+e)="+to_string(r-cap); INC(t+" 판"); if(!V(0,(1u<<m)-1)){INC(t+" x=L"); if(r<=cap)D1(t.c_str(),(1u<<m)-1);} }
int main(int c,char**v){ string what=v[1]; long N=atol(v[2]); rng.seed(atoll(v[3])); double T=atof(v[4]); auto t0=chrono::steady_clock::now(); long i=0; for(;i<N;i++){ if((i&63)==0&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()>T)break; if(what=="A1")testA(false); if(what=="A2")testA(true); if(what=="C")testChain(); if(what=="K")testK(); if(what=="S")testPass(); if(what=="M")testM(); if(what=="B")testB(); if(what=="U")testU(); if(what=="N")testN(); if(what=="L")testL(); if(what=="D")testD(); } printf("== %s 판 %ld\n",what.c_str(),i); for(auto&p:C) printf("%s = %llu\n",p.first.c_str(),(unsigned long long)p.second); }
