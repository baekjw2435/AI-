"""core.cpp + 짝수 덩어리 정리 → coreE.cpp ; vchk.cpp + 같은 규칙(따로 씀) → vchkE.cpp"""
s=open('core.cpp').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("inline void dec(int g){ if(fr[g]==cap_[g]){uat[g]=usedL.size();usedL.push_back(g);} fr[g]--; } inline void inc(int g){ fr[g]++;",
"""static u16 ecn[256][256]; alignas(32) static u64 EX[256][4],ET[256][4]; // adjacency of the words that are really left
inline void eoff(int g){ int t=to[g]; for(int s:src[g]) if(--ecn[s][t]==0){ EX[s][t>>6]&=~(1ull<<(t&63)); ET[t][s>>6]&=~(1ull<<(s&63)); } } inline void eon(int g){ int t=to[g]; for(int s:src[g]) if(ecn[s][t]++==0){ EX[s][t>>6]|=1ull<<(t&63); ET[t][s>>6]|=1ull<<(s&63); } }
inline void dec(int g){ if(fr[g]==cap_[g]){uat[g]=usedL.size();usedL.push_back(g);} if(--fr[g]==0) eoff(g); } inline void inc(int g){ if(fr[g]++==0) eon(g);""")
EV=r'''
// ---------------- even-component theorem: in a strongly connected component of undetermined syllables without odd cycle (single private loops aside) every live loop syllable is a win
int EVEN=0; u64 ecall=0,eok=0; struct Q4{ u64 w[4]; bool has(int i)const{return w[i>>6]>>(i&63)&1;} void set(int i){w[i>>6]|=1ull<<(i&63);} void clr(int i){w[i>>6]&=~(1ull<<(i&63));} bool any()const{return w[0]|w[1]|w[2]|w[3];} };
#define FQ(x,b) for(int _k=0;_k<4;_k++) for(u64 _v=(b).w[_k];_v;_v&=_v-1) for(int x=_k*64+__builtin_ctzll(_v),_o=1;_o;_o=0)
inline Q4 qand(const u64*a,const Q4&b){ Q4 r; for(int i=0;i<4;i++) r.w[i]=a[i]&b.w[i]; return r; }
struct EvR{ Q4 C,A,U; int o0; }; // component, colour class, undetermined set at that time
struct Even{ Q4 W,D,U,ALL,add; int ord[256],at[256],ev[256]; u8 ty[256]; int t; vector<EvR> rs; int st[2048],sp; vector<vector<int>> self; int dfn[256],low[256],tc,sk[256],sn; Q4 on;
  void init(){ ALL=Q4{{0,0,0,0}}; for(int i=0;i<S;i++) ALL.set(i); self.assign(S,{}); for(int g=0;g<E;g++) for(int x:src[g]) if(x==to[g]) self[x].push_back(g); }
  inline void mk(int s,int k,int e){ ty[s]=k; ev[s]=e; ord[s]=t; at[t++]=s; (k==0?D:W).set(s); st[sp++]=s; }
  inline void chk(int s){ if(W.has(s)||D.has(s)) return; const u64*x=EX[s]; if((x[0]&~W.w[0])|(x[1]&~W.w[1])|(x[2]&~W.w[2])|(x[3]&~W.w[3])) return; mk(s,0,0); }
  void run(){ while(sp){ int y=st[--sp]; Q4 n; for(int i=0;i<4;i++) n.w[i]=ET[y][i]&~W.w[i]&~D.w[i]; if(D.has(y)){ FQ(q,n) mk(q,1,0); } else { FQ(q,n) chk(q); } } }
  void comp(const Q4&C,int root){ bool lv=false; FQ(u,C){ int p=0; for(int g:self[u]) if(fr[g]){ for(int x:src[g]) if(x!=u&&U.has(x)) return; p+=fr[g]; } if(p>1) return; if(p) lv=true; } if(!lv) return; Q4 A{{0,0,0,0}},B{{0,0,0,0}},seen=A; A.set(root); seen.set(root); int q[256],h=0,n=0; q[n++]=root; while(h<n){ int u=q[h++]; bool a=A.has(u); Q4 x=qand(EX[u],C); x.clr(u); Q4&same=a?A:B,&oth=a?B:A; for(int i=0;i<4;i++) if(x.w[i]&same.w[i]) return; FQ(v,x) if(!seen.has(v)){ seen.set(v); oth.set(v); q[n++]=v; } } rs.push_back({C,A,U,0}); int e=rs.size()-1; FQ(u,C){ for(int g:self[u]) if(fr[g]){ add.set(u); ev[u]=e; } } }
  void go(int v){ dfn[v]=low[v]=++tc; sk[sn++]=v; on.set(v); Q4 n=qand(EX[v],U); FQ(x,n){ if(!dfn[x]){ go(x); low[v]=min(low[v],low[x]); } else if(on.has(x)) low[v]=min(low[v],dfn[x]); } if(low[v]==dfn[v]){ Q4 C{{0,0,0,0}}; int x; do{ x=sk[--sn]; on.clr(x); C.set(x); }while(x!=v); comp(C,v); } }
  int eval(int y){ W=D=Q4{{0,0,0,0}}; t=sp=0; rs.clear(); for(int s=0;s<S;s++) if(!(EX[s][0]|EX[s][1]|EX[s][2]|EX[s][3])) mk(s,0,0); run();
    while(!W.has(y)&&!D.has(y)){ for(int i=0;i<4;i++) U.w[i]=ALL.w[i]&~W.w[i]&~D.w[i]; add=on=Q4{{0,0,0,0}}; memset(dfn,0,sizeof(int)*S); tc=sn=0; size_t r0=rs.size(); go(y); if(!add.any()) return 0; for(size_t i=r0;i<rs.size();i++) rs[i].o0=t; FQ(s,add) mk(s,2,ev[s]); if(W.has(y)) break; run(); } return W.has(y)?1:2; }
  int box(int y){ // explanation of the mark at y, newest mark first
    Q4 need{{0,0,0,0}}; need.set(y); mg.clear(); struct A3{int g,t,o;}; static vector<A3> ab; ab.clear();
    for(int o=ord[y];o>=0;o--){ int s=at[o]; if(!need.has(s)) continue; if(ty[s]==0){ for(int g:outE[s]){ if(fr[g]) need.set(to[g]); else ab.push_back({g,to[g],o}); } }
      else if(ty[s]==1){ int b=-1; float bc=1e9; for(int g:outE[s]) if(fr[g]&&D.has(to[g])&&ord[to[g]]<o){ float c=ic(g,1,255)+(need.has(to[g])?0:0.3f)+1e-4f*ord[to[g]]; if(c<bc){bc=c;b=g;} } if(b<0) abort(); mg.add(b,1,UI); need.set(to[b]); }
      else { const EvR&R=rs[ev[s]]; Q4 V=R.C; int q[256],h=0,n=0; FQ(u,R.C) q[n++]=u; while(h<n){ int u=q[h++]; Q4 x=qand(EX[u],R.U); for(int i=0;i<4;i++) x.w[i]&=~V.w[i]; FQ(v,x){ V.set(v); q[n++]=v; } }
        for(int k=0;k<n;k++){ int u=q[k]; bool c=R.C.has(u); for(int g:outE[u]){ int v=to[g]; if(!R.U.has(v)){ if(fr[g]) need.set(v); else if(D.has(v)&&ord[v]<R.o0) mg.add(g,0,0); else ab.push_back({g,v,R.o0}); continue; } if(fr[g]||v==u) continue; if(c){ if(R.C.has(v)){ if(R.A.has(u)==R.A.has(v)) mg.add(g,0,0); } else if(!V.has(v)) mg.add(g,0,0); } else if(R.C.has(v)||!V.has(v)) mg.add(g,0,0); }
          if(c){ bool pres=false; for(int g:self[u]) if(fr[g]){ pres=true; mg.add(g,u==s?1:0,1); for(int x:src[g]) if(x!=u) need.set(x); } bool room=!pres; for(int g:self[u]) if(!fr[g]){ if(room&&src[g].size()==1){ room=false; mg.add(g,0,1); } else mg.add(g,0,0); } } } } }
    for(auto&a:ab) if(!(W.has(a.t)&&need.has(a.t)&&ord[a.t]<a.o)) mg.add(a.g,0,0); CM.clear(); return mg.store(y,W.has(y)); }
} EVN; inline int evenBox(int y){ ecall++; int r=EVN.eval(y); if(!r) return -1; eok++; return EVN.box(y); }
'''
r("static Norm NX; int LA=1;",EV+"static Norm NX; int LA=1;")
r("  if(LA) for(int g:outE[y]) if(al[g]","  if(EVEN==2){ int b2=evenBox(y); if(b2>=0) return b2; }\n  if(LA) for(int g:outE[y]) if(al[g]")
r("if(c>=0) return solvedW(y,g,c); }\n  return -1; }","if(c>=0) return solvedW(y,g,c); }\n  if(EVEN==1){ int b2=evenBox(y); if(b2>=0) return b2; }\n  return -1; }")
r("if(T.get(x.k)){ back(s); inc(x.g); continue; } }","if(T.get(x.k)){ back(s); inc(x.g); continue; } if(EVEN){ int b3=evenBox(z); if(b3>=0){ back(s); inc(x.g); x.box=b3; continue; } } }")
r("mg.init(); clo.init();","mg.init(); clo.init(); EVN.init(); for(int g=0;g<E;g++) if(fr[g]) eon(g);")
r('else if(s=="LEMMA") LEMMA=x;','else if(s=="LEMMA") LEMMA=x; else if(s=="EVEN") EVEN=x;')
r('puts("D"); fflush(stdout); continue; }','puts("D"); fflush(stdout); if(EVEN) fprintf(stderr,"EVEN calls %llu ok %llu\\n",(unsigned long long)ecall,(unsigned long long)eok); continue; }')
open('lp/coreE.cpp','w').write(s)
s=open('../r5_chk/vchk.cpp').read()
r("      if(!ch) break; }\n    if(!ok)",r'''      if(!ch){ // even-component rule, written separately from the solver: strongly connected parts of the undecided reachable syllables
        VI idx(N,0),lw(N,0),stk; vector<char> ons(N,0); int cnt=0; vector<VI> comps; function<void(int)> dfs=[&](int v){ idx[v]=lw[v]=++cnt; stk.push_back(v); ons[v]=1; for(int g:out[v]) if(alive[g]&&!S[to[g]]){ int t=to[g]; if(!idx[t]){ dfs(t); lw[v]=min(lw[v],lw[t]); } else if(ons[t]) lw[v]=min(lw[v],idx[t]); } if(lw[v]==idx[v]){ VI c; while(true){ int t=stk.back(); stk.pop_back(); ons[t]=0; c.push_back(t); if(t==v) break; } comps.push_back(c); } };
        dfs(x.y); VI wins; for(auto&c:comps){ set<int> in_(c.begin(),c.end()); bool good=true; VI lv; for(int z:c){ int tot=0; bool sure=false; for(int g:in[z]) if(alive[g]&&canplay(g,z)){ for(int s:src[g]) if(s!=z&&!S[s]) good=false; tot+=hi[g]; if(lo[g]==1&&hi[g]==1) sure=true; } if(tot>1) good=false; if(sure) lv.push_back(z); } if(!good||lv.empty()) continue;
          map<int,int> col; col[c[0]]=0; VI w{c[0]}; for(size_t i=0;i<w.size()&&good;i++) for(int g:out[w[i]]) if(alive[g]&&to[g]!=w[i]&&in_.count(to[g])){ auto it=col.find(to[g]); if(it==col.end()){ col[to[g]]=1-col[w[i]]; w.push_back(to[g]); } else if(it->second==col[w[i]]){ good=false; break; } } if(good) for(int z:lv) wins.push_back(z); }
        for(int z:wins){ S[z]='V'; for(int g:in[z]) alive[g]=0; ch=true; } if(ch){ how="even"; settle(); } }
      if(!ch) break; }
    if(!ok)''')
open('lp/vchkE.cpp','w').write(s)
