// sc.hpp : 훔치기까지 넣은 "늘 이기는/지는 글자" 고정점. 판은 구간으로 준다: 말 묶음 g 의 남은 수는 lo[g] 이상 hi[g] 이하.
// 뜻(튼튼한 사실): W(s) = 이 판에서 시작해 어떻게 두어 s 에 오더라도(아래 조건의 말이 안 쓰인 동안) 받은 쪽이 이긴다. L(s) = 진다.
//  기본: W(s) <- 반드시 남은 말 g(s 에서 낼 수 있음)가 L 로 간다.  L(s) <- 남았을 수 있는 모든 말이 W 로 간다(없어도 된다).
//  제자리만(TERM): s 에서 산 말이 s 에서만 낼 수 있는 제자리말뿐이고 그 수가 정확히 알려져 있으면 홀수 W, 짝수 L.
//  훔치기(STEAL): s 에서만 낼 수 있는 제자리말 l 이 꼭 1개, s 의 다른 산 제자리말은 없고, 나가는 산 말 m 마다 P=(m 하나 씀), Q=(m 하나, l 씀) 두 판의 산 말 그림을 합쳐 to(m) 에서 걸을 때 s 에 닿지 못하면 W(s).
#pragma once
#include <bits/stdc++.h>
using namespace std; typedef unsigned char u8; typedef vector<int> VI;
struct Gr{ int S,E; VI to,cap; vector<VI> src,out,inn; vector<u8> self; /* self: s 에서만 낼 수 있는 제자리말 */ void fin(){ out.assign(S,{}); inn.assign(S,{}); self.assign(E,0); for(int g=0;g<E;g++){ for(int s:src[g]) out[s].push_back(g); inn[to[g]].push_back(g); self[g]=src[g].size()==1&&src[g][0]==to[g]; } } };
struct St{ vector<u8> v; /* 0 모름 1 W 2 L 3 은 안 씀 */ vector<u8> lp; /* W 가 제자리말에 기댄 것: 처음 받을 때만 맞다 */ VI nl,sl; /* 산 나가는 말 묶음 수(제자리말 뺀 것), 산 제자리말 묶음 수 */ };
struct SC{ const Gr&G; VI lo,hi; St st; VI q; int nst=0; SC(const Gr&g):G(g),lo(g.E,0),hi(g.E,0){}
  void mark(St&t,int s,int w){ if(t.v[s]) return; t.v[s]=w; q.push_back(s); }
  void chk(St&t,const VI&l,const VI&h,int s){ if(t.v[s]||t.nl[s]) return; if(!t.sl[s]){ mark(t,s,2); return; } int k=0; for(int g:G.out[s]) if(G.self[g]&&h[g]){ if(l[g]!=h[g]) return; k+=h[g]; } mark(t,s,k&1?1:2); if(k&1) t.lp[s]=1; }
  void run(St&t,const VI&l,const VI&h){ while(!q.empty()){ int s=q.back(); q.pop_back(); if(t.v[s]==2){ for(int g:G.inn[s]) if(l[g]>0) for(int x:G.src[g]) if(!t.v[x]) mark(t,x,1); } else { for(int g:G.inn[s]) if(h[g]>0&&!G.self[g]) for(int x:G.src[g]){ t.nl[x]--; chk(t,l,h,x); } } } }
  void init(){ st.v.assign(G.S,0); st.lp.assign(G.S,0); st.nl.assign(G.S,0); st.sl.assign(G.S,0); for(int g=0;g<G.E;g++) if(hi[g]){ if(G.self[g]) st.sl[G.to[g]]++; else for(int x:G.src[g]) st.nl[x]++; } q.clear(); for(int s=0;s<G.S;s++) chk(st,lo,hi,s); run(st,lo,hi); }
  // g 를 하나 쓴 판으로: 사실은 그대로 남는다(튼튼하므로). 산 말 수만 줄인다
  void use(St&t,VI&l,VI&h,int g){ bool was=h[g]>0; if(l[g]>0) l[g]--; h[g]--; if(was&&!h[g]){ if(G.self[g]){ t.sl[G.to[g]]--; chk(t,l,h,G.to[g]); } else if(t.v[G.to[g]]!=1) for(int x:G.src[g]){ t.nl[x]--; chk(t,l,h,x); } } else if(G.self[g]) chk(t,l,h,G.to[g]); run(t,l,h); }
  int why=-1,whya=-1; long nchk=0;
  // 판 (l0,h0) 에서 s 를 지금 받았을 때, 나가는 산 말 m 마다 P=Q 인가. 사실 st 는 튼튼해서 그대로 쓴다
  bool same(int s,int l,const VI&l0,const VI&h0){ for(int m:G.out[s]) if(h0[m]>0&&!G.self[m]&&st.v[G.to[m]]!=1){ nchk++; int z=G.to[m]; if(z==s) return false; St base=st; VI a=l0,b=h0; /* st 는 (lo,hi) 로 센 것이라 h0 에서 이미 없어진 말을 뺀다 */ q.clear(); for(int g=0;g<(int)b.size();g++) if(hi[g]&&!h0[g]){ if(G.self[g]) base.sl[G.to[g]]--; else if(base.v[G.to[g]]!=1) for(int x:G.src[g]) base.nl[x]--; }
        St t=base; q.clear(); use(t,a,b,m); VI a2=l0,b2=h0; St t2=base; q.clear(); use(t2,a2,b2,l); use(t2,a2,b2,m); why=m;
        if(t.v[z]||t2.v[z]){ if(t.v[z]==t2.v[z]) continue; return false; }
        vector<u8> R(G.S,0); VI bq{z}; R[z]=1; for(size_t i=0;i<bq.size();i++) for(int g:G.out[bq[i]]) if(b2[g]>0){ int x=G.to[g]; if(R[x]&&x!=s) continue; if(t.v[x]==1&&t2.v[x]==1) continue; if(x==s) return false; R[x]=1; bq.push_back(x); } } why=-1; return true; }
  bool steal(int s,bool now=false){ int l=-1; why=whya=-1; for(int g:G.out[s]) if(hi[g]&&G.self[g]){ if(l>=0||lo[g]!=1||hi[g]!=1) return false; l=g; } if(l<0) return false; if(now) return same(s,l,lo,hi);
    // 나중에 처음 받을 때: 그사이 안 쓰였다고 장담할 수 있는 말은 사실이 있는 글자로 가는 말과 s 로 가는 말(들어온 말 하나 빼고)뿐이다
    VI l1(G.E,0); for(int g=0;g<G.E;g++) if(st.v[G.to[g]]||G.to[g]==s) l1[g]=lo[g];
    bool any=false; for(int a:G.inn[s]) if(hi[a]&&!G.self[a]){ any=true; VI l2=l1,h2=hi; if(l2[a]>0) l2[a]--; h2[a]--; if(!same(s,l,l2,h2)){ whya=a; return false; } } return any; }
  VI ord; long nnow=0; void full(int cur=-1){ init(); ord.clear(); bool ch=true; while(ch){ ch=false; if(cur>=0&&st.v[cur]) return; for(int s=0;s<G.S;s++) if(s!=cur&&!st.v[s]&&st.sl[s]&&steal(s)){ nst++; ord.push_back(s); q.clear(); mark(st,s,1); st.lp[s]=1; run(st,lo,hi); ch=true; if(cur>=0&&st.v[cur]) return; } } if(cur>=0&&!st.v[cur]&&st.sl[cur]&&steal(cur,true)){ st.v[cur]=1; st.lp[cur]=1; nnow++; } }
};
