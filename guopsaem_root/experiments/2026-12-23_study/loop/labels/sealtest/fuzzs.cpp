// 봉인 규칙 시험: 모르는 자리 h를 지난 뒤에는 뺀 단어(gst)가 되살아나는 놀이. h 전에는 뺀 단어를 못 낸다.
#include "axs.hpp"
#include "vs.hpp"
#include <random>
using namespace ax; typedef long long ll;
struct Game{ int S,G,h,states; std::vector<int> end,n,gst,mul; std::vector<std::vector<u8>> can; std::vector<signed char> r,p;
  int left(int g,int c)const{ return c/mul[g]%(n[g]+gst[g]+1); }
  int real(int s,int c){ signed char&x=r[s*states+c]; if(x>=0) return x; int v=0; for(int g=0;g<G&&!v;g++) if(can[g][s]&&left(g,c)&&!real(end[g],c-mul[g])) v=1; return r[s*states+c]=v; }
  int pre(int s,int c,const std::vector<u8>*D=nullptr){ if(s==h) return real(s,c); signed char&x=p[s*states+c]; if(x>=0) return x; int v=0; for(int g=0;g<G&&!v;g++) if(can[g][s]&&left(g,c)>gst[g]&&!(D&&(*D)[g])&&!pre(end[g],c-mul[g],D)) v=1; return p[s*states+c]=v; }
};
int main(int ac,char**av){ ll N=atoll(av[1]); std::mt19937_64 R(atoll(av[2])*1000003+7); auto rnd=[&](int n){return (int)(R()%n);}; double lim=ac>3?atof(av[3]):1e9; auto t0=std::chrono::steady_clock::now();
  ll games=0,tests=0,dec=0,hr_dec=0,sealdec=0,open_=0,seal_inv=0,bad=0,badinv=0,dis=0; ll negA[5]={},negB[5]={}; ll ck=0,ckacc=0,ckbad=0; std::map<std::string,ll> how; ll oddy=0; const char*nn[5]={"뺀 단어를 안 봄","들어오는 단어를 안 봄","문 수를 안 봄","봉인을 전혀 안 봄","같이 쓰는 고리를 안 봄"};
  for(ll it=0;it<N;it++){ if(!(it&255)&&std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count()>lim) break;
    Game g; g.S=3+rnd(4); g.h=rnd(g.S); std::vector<std::array<int,4>> pl; // src,end,n,gst
    std::vector<int> cv(g.S); for(int i=0;i<g.S;i++) cv[i]=rnd(5)?i:rnd(g.S);
    int nz=1+rnd(2); std::vector<u8> isz(g.S,0); for(int k=0;k<nz;k++){ int z=rnd(g.S); if(z==g.h||isz[z]) continue; isz[z]=1; pl.push_back({z,z,1+rnd(3),rnd(12)==0}); if(rnd(4)) { int s=rnd(g.S); if(s!=z) pl.push_back({s,z,rnd(8)?1:2,rnd(12)==0}); } for(int e=1+rnd(2);e--;){ int t=rnd(3)?rnd(g.S):g.h; if(t!=z) pl.push_back({z,t,1,rnd(5)==0}); } }
    int ex=1+rnd(6); while(ex--){ int s=rnd(g.S),t=rnd(3)?rnd(g.S):g.h; if(isz[t]&&rnd(4)) continue; int gh=rnd(4)==0; pl.push_back({s,t,gh&&rnd(2)?0:1+(rnd(6)==0),gh}); }
    for(int e=1+rnd(2);e--;){ pl.push_back({g.h,rnd(g.S),rnd(3)?1:0,1}); }
    g.G=0; int mu=1; for(auto&q:pl){ int T=q[2]+q[3]; if(!T) continue; if(mu*(T+1)>4000||g.G>=12) break; std::vector<u8> cn(g.S,0); for(int a=0;a<g.S;a++) if(a==q[0]||cv[a]==q[0]) cn[a]=1; g.can.push_back(cn); g.end.push_back(q[1]); g.n.push_back(q[2]); g.gst.push_back(q[3]); g.mul.push_back(mu); mu*=T+1; g.G++; }
    g.states=mu; g.r.assign((size_t)g.S*mu,-1); g.p=g.r; games++; int gc=0; for(int i=0;i<g.G;i++) gc+=g.gst[i]*g.mul[i];
    Board B; B.init(g.S); for(int i=0;i<g.G;i++){ std::vector<int> s; for(int a=0;a<g.S;a++) if(g.can[i][a]) s.push_back(a); B.add(s,g.end[i],std::max(1,g.n[i]+g.gst[i])); }
    Reducer rd(B),r0(B); rd.hole=r0.hole=g.h; rd.seal=true; rd.ghost.resize(g.G); for(int i=0;i<g.G;i++) rd.ghost[i]=g.gst[i]>0;
    vh::Ctx V; V.E=g.G; V.N=g.S; V.hole=g.h; V.seal=true; V.virt.resize(g.G); for(int i=0;i<g.G;i++) V.virt[i]=g.gst[i]>0; V.src=B.src; V.to=B.end; V.cap=B.size; V.out=B.out; V.in.assign(g.S,{}); for(int i=0;i<g.G;i++) V.in[g.end[i]].push_back(i);
    for(int bx=0;bx<5;bx++){ std::vector<u8> lo(g.G),hi(g.G); int st=rnd(3); for(int i=0;i<g.G;i++){ int s=g.n[i],a=rnd(s+1),b=rnd(s+1); if(a>b) std::swap(a,b); if(bx==0) a=b=s; else if(st==0) a=b; else if(st==1&&rnd(4)) a=b; else if(st==2&&rnd(3)) a=b=s; lo[i]=a; hi[i]=b; }
      std::vector<int> cs; std::function<void(int,int)> rec=[&](int i,int c){ if(i==g.G){cs.push_back(c);return;} for(int k=lo[i];k<=hi[i];k++) rec(i+1,c+k*g.mul[i]); }; rec(0,gc);
      for(int y=0;y<g.S;y++){ if(y==g.h) continue; tests++; int d0=r0.run(y,lo.data(),hi.data(),F_ALL); std::vector<u8> D0=r0.dead; int d=rd.run(y,lo.data(),hi.data(),F_ALL); bool seal=d!=d0||D0!=rd.dead;
        if(d!=OPEN){ dec++; sealdec+=seal; for(int c:cs) if(g.pre(y,c)!=(d==WIN)){ bad++; break; } }
        else { open_++; if(seal){ seal_inv++; Game q=g; std::fill(q.p.begin(),q.p.end(),-1); std::set<std::pair<int,int>> seen; std::vector<std::pair<int,int>> stk; bool w=false; for(int c:cs) stk.push_back({y,c}); while(!stk.empty()&&!w){ auto z=stk.back(); stk.pop_back(); if(z.first==g.h||!seen.insert(z).second) continue; if(q.pre(z.first,z.second,&rd.dead)!=g.pre(z.first,z.second)) w=true; for(int k=0;k<g.G;k++) if(g.can[k][z.first]&&!rd.dead[k]&&g.left(k,z.second)>g.gst[k]) stk.push_back({g.end[k],z.second-g.mul[k]}); } badinv+=w; } }
        for(int res=0;res<2;res++){ V.B.clear(); V.st.clear(); vh::Box x; x.y=y; x.res=res; for(int i=0;i<g.G;i++) x.c.push_back({i,lo[i],hi[i]}); int id=0; std::vector<vh::Box> kb; for(int w=0;w<g.G;w++) if(g.can[w][y]&&hi[w]&&g.end[w]!=g.h){ bool tr=true; for(int c:cs) if(g.left(w,c)>g.gst[w]&&g.pre(g.end[w],c-g.mul[w])!=1-res){tr=false;break;} if(!tr||rnd(5)==0) continue; vh::Box b; b.y=g.end[w]; b.res=1-res; for(int i=0;i<g.G;i++) b.c.push_back({i,i==w?std::max<int>(lo[i],1)-1:lo[i],i==w?hi[i]-1:hi[i]}); kb.push_back(b); x.k.push_back({w,++id}); }
          V.B[0]=x; for(size_t i=0;i<kb.size();i++) V.B[i+1]=kb[i]; bool truth=true; for(int c:cs) if(g.pre(y,c)!=res){ truth=false; break; }
          ck++; bool ok=vh::check(V); if(ok){ ckacc++; for(auto&p:V.st) how[p.first]+=p.second; if(!truth){ ckbad++; if(ckbad<4){ printf("틀림! y %d h %d res %d:",y,g.h,res); for(int i=0;i<g.G;i++){ printf(" ["); for(int s:B.src[i]) printf("%d ",s); printf("->%d n%d g%d %d..%d]",g.end[i],g.n[i],g.gst[i],lo[i],hi[i]); } puts(""); } } }
          bool k0=kb.empty(); int da=k0&&d!=OPEN&&(d==WIN)==(res==1)&&!ok, db=k0&&ok&&!V.st.count("move")&&!(d!=OPEN&&(d==WIN)==(res==1)); if(da||db){ dis++; static int A=0,Bc=0; int d1=r0.run(y,lo.data(),hi.data(),F_ALL); if((da?A:Bc)++<2){ printf("%s y%d h%d res%d d0 %d how %s:",da?"둘째만":"첫째만",y,g.h,res,d1,V.st.empty()?"":V.st.rbegin()->first.c_str()); for(int i=0;i<g.G;i++){ printf(" ["); for(int s:B.src[i]) printf("%d ",s); printf("->%d g%d %d..%d]",g.end[i],g.gst[i],lo[i],hi[i]); } puts(""); } }
          bool (*F[5])(vh::Ctx&)={vh::neg_ghost,vh::neg_in,vh::neg_door,vh::neg_all,vh::neg_shared}; for(int k=0;k<5;k++) if(F[k](V)){ negA[k]++; negB[k]+=!truth; } } } } }
  printf("게임 %lld 상자 %lld | 규칙이 답을 정함 %lld (봉인 덕분 %lld) 틀림 %lld | 답은 못 정하고 단어만 지움(봉인 덕분) %lld 틀림 %lld\n",games,tests,dec,sealdec,bad,seal_inv,badinv);
  printf("상자 검사기 %lld개 중 받아들임 %lld 틀림 %lld | 두 검사기 어긋남 %lld |",ck,ckacc,ckbad,dis); for(auto&p:how) printf(" %s %lld",p.first.c_str(),p.second); puts("");
  for(int k=0;k<5;k++) printf("일부러 망가뜨림(%s): 받아들임 %lld 틀림 %lld\n",nn[k],negA[k],negB[k]); }
