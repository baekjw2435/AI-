"""mkZ.py : coreP12j.cpp 를 고쳐 coreZ.cpp(짐작 층 + 증명 층)를 만든다"""
s=open('lp/coreP12j.cpp').read()
def rp(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# 1. 상자 목록을 층마다 따로: LBS[0]=짐작, LBS[1]=증명
rp("vector<WL> LB[2];\n","vector<WL> LBS[2][2]; int MD=0; vector<u8> OM,OA; vector<int> OKEY; vector<u8> LAY; /* 상자의 층 */ vector<u8> DOMW;\n#define LB LBS[MD]\ninline bool blk(int g){ return MD==0&&OA[to[g]]; }\n")
rp("template<bool SMALL> int probe(int r,int y,size_t fromid=0,int lim=1<<30){ WL&L=LB[r][y]; if(","template<bool SMALL> int probe1(WL&L,size_t fromid=0,int lim=1<<30){ if(")
rp("// 실은 묶음: 따로 두고","template<bool SMALL> int probe(int r,int y,size_t fromid=0,int lim=1<<30){ int b=probe1<SMALL>(LBS[MD][r][y],fromid,lim); if(MD==0&&(b<0||SMALL)){ int c=probe1<SMALL>(LBS[1][r][y],fromid,b<0?lim:boxes[b].n); if(c>=0) b=c; } return b; }\n// 실은 묶음: 따로 두고")
rp("int bestBox(int r,int y,int g,float lim,float*out=nullptr,int maxc=24){ WL&L=LB[r][y]; int best=-1; int cnt=0; float bc=lim; wlscan(","int bestBox(int r,int y,int g,float lim,float*out=nullptr,int maxc=24){ int best=-1; float bc=lim; for(int md=MD;md<2;md++){ WL&L=LBS[md][r][y]; int cnt=0; wlscan(")
rp("return ++cnt>=maxc; }); if(out)*out=bc;","return ++cnt>=maxc; }); } if(out)*out=bc;")
# 2. 짐작 층에서는 짐작한 글자로 가는 단어를 없는 셈 친다
rp("int norm(Norm&N,int cur){ // 0 undecided, 1 W, 2 L\n","const int ASM=1<<20; int norm(Norm&N,int cur){ // 0 undecided, 1 W, 2 L\n")
rp("  for(int g=0;g<E;g++) if(al[g]) for(int s:src[g]) oc[s]++;\n","  if(MD==0) for(int g=0;g<E;g++) if(OA[to[g]]){ al[g]=0; N.why[g]=ASM; N.ord[g]=-1; }\n  for(int g=0;g<E;g++) if(al[g]) for(int s:src[g]) oc[s]++;\n")
rp("if(mk[y]==2){ for(int g:inE[y]) if(al[g]) for(int s:src[g]) if(!mk[s])","if(mk[y]==2){ for(int g:inE[y]) if(al[g]||(blk(g)&&fr[g])) for(int s:src[g]) if(!mk[s])")
rp("if(N.mk[y]==2){ for(int g:outE[y]) if(!fr[g]) mg.add(g,0,0); else del(N,g); }","if(N.mk[y]==2){ for(int g:outE[y]) if(blk(g)&&N.why[g]==ASM) continue; else if(!fr[g]) mg.add(g,0,0); else del(N,g); }")
rp("int c=N.why[g]; if(c>=0) mark(N,c); else if(c<=-2) door(N,-c-2); else abort(); }","int c=N.why[g]; if(c==ASM) return; if(c>=0) mark(N,c); else if(c<=-2) door(N,-c-2); else { if(MD) abort(); BADP=true; } }")
rp("struct Clo{","bool BADP=false; u64 nbadp=0; struct Clo{")
rp("void term(Norm&N,int y){ int it=N.lit[y]; for(int g:outE[y]){ if(!fr[g])","void term(Norm&N,int y){ int it=N.lit[y]; for(int g:outE[y]){ if(blk(g)&&N.why[g]==ASM) continue; if(!fr[g])")
rp("for(int g:inE[y]){ if(!fr[g]){ mg.add(g,0,0); continue; } ","for(int g:inE[y]){ if(blk(g)&&N.why[g]==ASM) continue; if(!fr[g]){ mg.add(g,0,0); continue; } ")
rp("for(int g:outE[s]) if(!R[to[g]]){ if(!fr[g]) mg.add(g,0,0); else del(N,g); } }\n} clo;","for(int g:outE[s]) if(!R[to[g]]){ if(blk(g)&&N.why[g]==ASM) continue; if(!fr[g]) mg.add(g,0,0); else del(N,g); } }\n} clo;")
rp("vector<int> dl,ul; for(int g:outE[y]){ if(!fr[g])","vector<int> dl,ul; for(int g:outE[y]){ if(blk(g)&&N.why[g]==ASM) continue; if(!fr[g])")
rp("if(N.why[g]==-1) abort(); clo.del(N,g); }\n    if(var==1&&dc.empty()) break;","if(N.why[g]==-1){ if(MD) abort(); BADP=true; continue; } clo.del(N,g); }\n    if(var==1&&dc.empty()) break;")
rp("if(b<0) abort(); mg.child(boxes[b],g); CM.push_back({g,b}); }","if(b<0){ if(MD) abort(); BADP=true; continue; } mg.child(boxes[b],g); CM.push_back({g,b}); }")
# 3. 점진 닫힘
rp("if(!Qd.empty()){ int y=Qd.back(); Qd.pop_back(); B4 n;","if(!Qd.empty()){ int y=Qd.back(); Qd.pop_back(); if(MD==0&&OA[y]) for(int g:inE[y]) if(fr[g]) for(int s:src[g]) if(!in(Wm,s)&&!in(Dm,s)){ rowx(s); setb(Wm,s); Jr.push_back({(u32)s,-1}); Qw.push_back(s); } B4 n;")
rp("void build(){ ","void build(){ if(MD==0) for(int y=0;y<S;y++) OA[y]=OM[y]&&(OKEY[y]<0||fr[OKEY[y]]>0); ")
rp("for(int g=0;g<E;g++) if(fr[g]) setal(g,fr[g]);","for(int g=0;g<E;g++) if(fr[g]&&!blk(g)) setal(g,fr[g]);")
# 4. 짐작한 글자가 실은 진다고 증명된 상자(예외)를 본다
rp("  if(LA&&!(EVF&2)) for(int g:outE[y])","  if(MD==0) for(int g:outE[y]) if(fr[g]&&OA[to[g]]&&!LBS[1][0][to[g]].id.empty()){ dec(g); int c=probe1<false>(LBS[1][0][to[g]]); inc(g); if(c>=0) return solvedW(y,g,c); }\n  if(LA&&!(EVF&2)) for(int g:outE[y])")
# 5. 정리: 증명 층은 버리지 않는다
rp("for(int r=0;r<2;r++) for(auto&l:LB[r]) for(u32 id:l.id) K(id);","for(int md=0;md<2;md++) for(int r=0;r<2;r++) for(auto&l:LBS[md][r]) for(u32 id:l.id) K(id);")
rp("LB[0].resize(S);LB[1].resize(S);","for(int md=0;md<2;md++) for(int r=0;r<2;r++) LBS[md][r].resize(S); OM.assign(S,0); OA.assign(S,0); OKEY.assign(S,-1);")
rp("else mid(z,cp_,cd,r,x.k,dep+1); back(s);","else mid(z,cp_,cd,r,x.k,dep+1); back(s);")
rp("if(r2!=cr) mism++; if(r2) r={r2==1?0:INF,r2==1?INF:0,staticBox(NX,z,r2)}; else abort(); }","if(r2!=cr) mism++; if(r2) r={r2==1?0:INF,r2==1?INF:0,staticBox(NX,z,r2)}; else r={cr==1?1u:1000u,cr==1?1000u:1u,-1}; }")
rp("{ Ply p_(dep+1); if(closure(to[x.g])) abort(); }","{ Ply p_(dep+1); if(closure(to[x.g])){ back(s); inc(x.g); res={1,1,-1}; put(res,nullptr); return; } }")
open('lp/coreZ.cpp','w').write(s)
print('ok',len(s))
s=open('lp/coreZ.cpp').read()
rp("else r={cr==1?1u:1000u,cr==1?1000u:1u,-1}; }","else { r={cr==1?1u:1000u,cr==1?1000u:1u,-1}; nodes+=200; if(nodes>=nodeStop){ stopf=true; rstf=true; } } }")
rp("int id=boxes.size(); boxes.push_back(b); act.push_back(AINC*0.5f); pin.push_back(0); { int m=255;","int id=boxes.size(); boxes.push_back(b); LAY.resize(id,1); LAY.push_back(MD); act.push_back(AINC*0.5f); pin.push_back(0); { int m=255;")
rp("inline void mid(int y,u32 tp,u32 td,V&res,u64 K,int dep){ if(!LG.empty()){","inline void mid(int y,u32 tp,u32 td,V&res,u64 K,int dep){ if(!LG.empty()&&MD==1){")
rp("if((nodes&1023)==0&&!LG.empty()) importAll();","if((nodes&1023)==0&&!LG.empty()&&MD==1) importAll();")
rp("int rd(){ int x;",r'''// ================= 증명 층: 짐작 층이 낸 전략을 온전한 판에서 한 수씩 확인한다. 여기서 만드는 상자는 모두 짐작 없이 참이다
struct Mode{ int o; Mode(int m){ o=MD; MD=m; } ~Mode(){ MD=o; } };
struct VS{ u64 call=0,hit=0,clo=0,made=0,kw=0,plan=0,plf=0,flW=0,flL=0,fail=0,alt=0,kill=0; double tp=0; } vs; double vend=0,vt0=0,vlast=0; u64 PLN=20000; int VLV=1,ALT=3,VRND=0; unordered_map<u64,int> vfM; bool needSw=false; double lastSw=0,tSw=0; vector<array<int,3>> vstk; int vmaxd=0;
int vprobe(int r,int y){ return probe1<false>(LBS[1][r][y]); }
void sweepDead(){ if(!needSw) return; double t=now(); if(t-lastSw<0.05||tSw>0.1*(t-vt0)) return; needSw=false; for(size_t i=0;i<boxes.size();i++) if(!LAY[i]&&!boxes[i].dead) for(auto&k:KD[i]) if(k.second>=0&&k.second<(int)i&&boxes[k.second].dead&&k.first>=0){ boxes[i].dead=1; break; } lastSw=now(); tSw+=lastSw-t; }
void killAt(int y,int res){ WL&L=LBS[0][res][y]; for(size_t i=0;i<L.id.size();i++){ Box&b=boxes[L.id[i]]; if(!b.dead&&ok(b)){ b.dead=1; vs.kill++; needSw=true; } } }
int plan(int y,u64 lim){ Mode m(0); sweepDead(); if(T.n>MAXTT*0.3) clearT(); vs.plan++; double t0=now(); build(); u64 k=0; int mb=0; int b=evalPos(y,k,mb); if(b<0){ nodeStop=nodes+lim; stopf=false; rstf=false; tend=vend; V R; mid(y,INF,INF,R,k,0); stopf=false; rstf=false; nodeStop=~0ull; b=R.box; } if(b<0) vs.plf++; vs.tp+=now()-t0; return b; }
void vprint(bool f=false){ double t=now(); if(!f&&t-vlast<10) return; vlast=t; size_t v[2]={0,0},q=0; for(int r=0;r<2;r++){ for(auto&l:LBS[1][r]) v[r]+=l.id.size(); for(auto&l:LBS[0][r]) q+=l.id.size(); } fprintf(stderr,"%.0f초 증명상자 W%zu L%zu 짐작상자 %zu 물음 %llu 덮임 %llu 닫힘 %llu 만듦 %llu(아는수 %llu) 계획 %llu(못 %llu, %.0f초) 뒤집힘 W%llu L%llu 다른수 %llu 실패 %llu 지움 %llu 엇 %llu 쓸기 %.1f초 메모리 %zuM 깊이 %zu/%d :",t-vt0,v[1],v[0],q,(unsigned long long)vs.call,(unsigned long long)vs.hit,(unsigned long long)vs.clo,(unsigned long long)vs.made,(unsigned long long)vs.kw,(unsigned long long)vs.plan,(unsigned long long)vs.plf,vs.tp,(unsigned long long)vs.flW,(unsigned long long)vs.flL,(unsigned long long)vs.alt,(unsigned long long)vs.fail,(unsigned long long)vs.kill,(unsigned long long)mism,tSw,pool.own()*4>>20,vstk.size(),vmaxd); for(size_t i=0;i<vstk.size()&&i<24;i++) fprintf(stderr," %d:%d/%d",vstk[i][0],vstk[i][1],vstk[i][2]); fprintf(stderr,"\n"); fflush(stderr); }
int verify(int y){ vs.call++; if((vs.call&63)==0){ vprint(); if(!LG.empty()){ Mode m(1); importAll(); } if(pool.own()>max<size_t>(hardMin,lastHard*2)) hardGC(); } Mode md(1); int b=vprobe(0,y); if(b<0) b=vprobe(1,y); if(b>=0){ vs.hit++; return b; } if(now()>vend||quitF) return -1;
  build(); int r=closure(y); if(r){ int r2=norm(NX,y); if(r2){ vs.clo++; return staticBox(NX,y,r2); } }
  vector<int> mv; for(int g:outE[y]) if(al[g]&&!in(Wm,to[g])) mv.push_back(g);
  for(int g:mv){ dec(g); int c=vprobe(0,to[g]); inc(g); if(c>=0){ vs.kw++; return solvedW(y,g,c); } }
  u64 fk=stKey(y); { auto it=vfM.find(fk); if(it!=vfM.end()&&it->second>=VLV) return -1; }
  vector<int> tried; auto was=[&](int g){ return std::find(tried.begin(),tried.end(),g)!=tried.end(); }; auto down=[&](int g,int i,int n){ vstk.push_back({g,i,n}); vmaxd=max(vmaxd,(int)vstk.size()); dec(g); int c=verify(to[g]); if(c>=0&&boxes[c].res==1) killAt(to[g],0); else if(c>=0) killAt(to[g],1); inc(g); vstk.pop_back(); return c; };
  for(int rd_=0;rd_<40&&(int)tried.size()<=ALT;rd_++){ int p=plan(y,PLN); if(p<0) break;
    if(boxes[p].res==1){ int g=-1; if(!KD[p].empty()&&KD[p][0].first>=0&&fr[KD[p][0].first]&&!was(KD[p][0].first)) g=KD[p][0].first;
      if(g<0){ vs.alt++; float bs=1e9; for(int q:mv) if(!was(q)&&!OM[to[q]]){ dec(q); int c=plan(to[q],PLN/8); if(c>=0&&boxes[c].res==0&&boxes[c].n<bs){ bs=boxes[c].n; g=q; } inc(q); } if(g<0) break; }
      int c=down(g,(int)tried.size(),-1); if(c>=0&&boxes[c].res==0){ vs.made++; return solvedW(y,g,c); }
      if(c>=0){ vs.flL++; killAt(y,1); } else { tried.push_back(g); if(now()>vend||quitF) return -1; } continue; }
    vector<pair<int,int>> od; for(int g:mv){ dec(g); int c=vprobe(1,to[g]); int k=c>=0?0:OM[to[g]]?1:2; inc(g); od.push_back({k,g}); } if(VRND){ for(size_t i=od.size();i>1;i--){ seed=sm64(seed); swap(od[i-1],od[seed%i]); } stable_sort(od.begin(),od.end(),[](auto&a,auto&b){return (a.first>0)<(b.first>0);}); } else stable_sort(od.begin(),od.end(),[](auto&a,auto&b){return a.first<b.first;});
    vector<Ch> cs; bool bad=false; for(size_t i=0;i<od.size();i++){ int g=od[i].second; int c=down(g,(int)i,(int)od.size()); if(c<0){ bad=true; break; } if(boxes[c].res==0){ vs.flW++; killAt(y,0); vs.made++; return solvedW(y,g,c); } Ch x{}; x.g=g; x.box=c; cs.push_back(x); }
    if(bad) break; vs.made++; int id=solvedL(y,cs); if(!LG.empty()) exportBox(id); return id; }
  if(now()<=vend&&!quitF){ vfM[fk]=VLV; vs.fail++; } return -1; }
int rd(){ int x;''')
rp("    if(q==-40){ char fn[512];",'''    if(q==-21){ int z=rd(),g=rd(); OM[z]=1; OKEY[z]=g; continue; } // 짐작: z를 받으면 이긴다(g가 남아 있는 동안만, g=-1이면 늘)
    if(q==-50){ int y=rd(); int np=rd(); vector<int> pr(np); for(int&x:pr){ x=rd(); dec(x); } double sc=0,pl=0; if(scanf("%lf %lf",&sc,&pl)!=2) return 1; vt0=now(); vend=vt0+sc; quitF=0; vlast=vt0; PLN=(u64)pl; vfM.clear(); int b=-1; for(VLV=1;b<0&&now()<vend&&!quitF;VLV++,PLN*=3){ vstk.clear(); b=verify(y); fprintf(stderr,"--- %d번째(한도 %llu) %s\\n",VLV,(unsigned long long)PLN,b<0?"?":boxes[b].res?"W":"L"); vprint(true); } size_t v=0; for(int r=0;r<2;r++) for(auto&l:LBS[1][r]) v+=l.id.size(); printf("%s 상자 %zu %.1f초 id %d 조건 %d\\n",b<0?"?":boxes[b].res?"W":"L",v,now()-vt0,b,b<0?0:boxes[b].n); fflush(stdout); for(int i=np-1;i>=0;i--) inc(pr[i]); continue; }
    if(q==-40){ char fn[512];''')
rp('else if(s=="CLEAR") clearT();','else if(s=="CLEAR") clearT(); else if(s=="ALT") ALT=x; else if(s=="VRND") VRND=x;')
open('lp/coreZ.cpp','w').write(s); print('ok2',len(s))
s=open('lp/coreZ.cpp').read()
rp("int p=plan(y,PLN); if(p<0) break;","int p=plan(y,PLN); for(u64 m=PLN*8;p<0&&m<=PLX&&now()<vend;m*=8) p=plan(y,m); if(p<0){ if(LOGF){ fprintf(stderr,\"못품 %d 깊이 %zu :\",y,vstk.size()); for(auto&a:vstk) fprintf(stderr,\" %d\",a[0]); fprintf(stderr,\"\\n\"); } break; }")
rp("int VLV=1,ALT=3,VRND=0;","int VLV=1,ALT=3,VRND=0,ORD=0,LOGF=0; u64 PLX=2000000;")
rp("int k=c>=0?0:OM[to[g]]?1:2;","int k=c>=0?0:(OM[to[g]]!=0)==(ORD==0)?1:2;")
rp('else if(s=="VRND") VRND=x;','else if(s=="VRND") VRND=x; else if(s=="ORD") ORD=x; else if(s=="LOGF") LOGF=x; else if(s=="PLX") PLX=x;')
open('lp/coreZ.cpp','w').write(s); print('ok3')
s=open('lp/coreZ.cpp').read()
rp("if(g<0){ vs.alt++; float bs=1e9; for(int q:mv) if(!was(q)&&!OM[to[q]]){","if(g<0){ vs.alt++; float bs=1e9; for(int ph=0;ph<2&&g<0;ph++) for(int q:mv) if(!was(q)&&omact(to[q])==(ph==1)){")
rp("int k=c>=0?0:(OM[to[g]]!=0)==(ORD==0)?1:2;","int k=c>=0?0:omact(to[g])==(ORD==0)?1:2;")
rp("int vprobe(int r,int y){","inline bool omact(int z){ return OM[z]&&(OKEY[z]<0||fr[OKEY[z]]>0); }\nint vprobe(int r,int y){")
rp("if(g<0) break; }\n      int c=down","if(g<0){ if(LOGF>1){ fprintf(stderr,\"수없음 %d 깊이 %zu 상자크기 %d 수 %zu :\",y,vstk.size(),(int)KD[p].size(),mv.size()); for(auto&a:vstk) fprintf(stderr,\" %d\",a[0]); fprintf(stderr,\"\\n\"); } break; } }\n      int c=down")
open('lp/coreZ.cpp','w').write(s); print('ok4')
s=open('lp/coreZ.cpp').read()
rp("if(MD==0&&OA[y]) for(int g:inE[y]) if(fr[g]) for(int s:src[g]) if(!in(Wm,s)&&!in(Dm,s)){ rowx(s); setb(Wm,s); Jr.push_back({(u32)s,-1}); Qw.push_back(s); } B4 n;","B4 n;")
rp("if(al[g]||(blk(g)&&fr[g])) for(int s:src[g]) if(!mk[s])","if(al[g]) for(int s:src[g]) if(!mk[s])")
i=s.index("void build(){ "); j=s.index("\n",i); L=s[i:j]; a="if(MD==0) for(int y=0;y<S;y++) OA[y]=OM[y]&&(OKEY[y]<0||fr[OKEY[y]]>0); "; assert a in L
body=L[len("void build(){ "):-2].replace(a,""); s=s[:i]+"void build1(){ "+body+" }\nvoid build(){ if(MD==0) for(int y=0;y<S;y++) OA[y]=OM[y]&&(OKEY[y]<0||fr[OKEY[y]]>0); while(true){ build1(); if(MD) return; runc(); bool ch=false; for(int z=0;z<S;z++) if(OA[z]&&in(Dm,z)){ OA[z]=0; ch=true; } if(!ch) return; } }"+s[j:]
rp("for(int ph=0;ph<2&&g<0;ph++) for(int q:mv) if(!was(q)&&omact(to[q])==(ph==1)){ dec(q); int c=plan(to[q],PLN/8);","for(int ph=0;ph<4&&g<0;ph++) for(int q:mv) if(!was(q)&&omact(to[q])==(ph==1||ph==3)){ dec(q); int c=plan(to[q],ph<2?PLN/8:ph==2?PLN*8:PLN);")
rp('''printf("%s 상자 %zu %.1f초 id %d 조건 %d\\n",b<0''','''fprintf(stderr,"글자별"); for(int z=0;z<S;z++) fprintf(stderr," %d:%d:%zu:%zu",z,(int)OM[z],LBS[1][1][z].id.size(),LBS[1][0][z].id.size()); fprintf(stderr,"\\n"); printf("%s 상자 %zu %.1f초 id %d 조건 %d\\n",b<0''')
open('lp/coreZ.cpp','w').write(s); print('ok5')
s=open('lp/coreZ.cpp').read()
# 5. 자리 전체를 적기, 값싼 승리 수 고르기
rp("i<vstk.size()&&i<24;i++) fprintf","i<vstk.size()&&(i<24||(LOGF&4));i++) fprintf")
rp("LOGF=0; u64 PLX","LOGF=0,GRD=0; u64 ngrd=0; u64 PLX")
rp('else if(s=="LOGF") LOGF=x;','else if(s=="LOGF") LOGF=x; else if(s=="GRD") GRD=x;')
rp("      if(g<0){ vs.alt++;",'''      if(GRD){ ngrd++; double bs=1e18; int bg=-1; for(int q:mv) if(!was(q)&&(q==g||!omact(to[q]))){ dec(q); int c=plan(to[q],PLN/8); if(c>=0&&boxes[c].res==0){ double w=0; for(int h:outE[to[q]]) if(fr[h]){ dec(h); if(vprobe(1,to[h])<0) w+=omact(to[h])?GRD:1; inc(h); } w=w*1000+boxes[c].n; if(w<bs){ bs=w; bg=q; } } inc(q); } if(bg>=0) g=bg; }
      if(g<0){ vs.alt++;''')
open('lp/coreZ.cpp','w').write(s); print('ok6')
s=open('lp/coreZ.cpp').read()
rp("    if(q==-40){ char fn[512];",'''    if(q==-52){ char fn[512]; if(scanf("%511s",fn)!=1) return 1; FILE*f=fopen(fn,"w"); vector<int> st; unordered_set<int> seen; for(int r=0;r<2;r++) for(auto&l:LBS[1][r]) for(u32 id:l.id) if(!boxes[id].dead&&seen.insert(id).second) st.push_back(id); size_t k=st.size(); dump2(st,seen,f); fclose(f); printf("D %zu\\n",k); fflush(stdout); continue; } // 증명 층의 상자를 모두 적는다
    if(q==-40){ char fn[512];''')
open('lp/coreZ.cpp','w').write(s); print('ok7')
s=open('lp/coreZ.cpp').read()
# 6. 계단: 막은 단어를 묶음씩 되살리며, 앞 단계의 상자를 길잡이로 다시 증명한다
rp("int verify(int y){ vs.call++;",'''vector<int> NEWG; vector<u8> isN; u64 nhint=0,nhW=0,nhL=0; int HINT=1;
int hintBox(int y){ if(NEWG.empty()||!HINT) return -1; vector<pair<int,int>> z; for(int g:NEWG){ int c=0; while(fr[g]){ dec(g); c++; } if(c) z.push_back({g,c}); } int b=-1; if(!z.empty()){ b=vprobe(0,y); if(b<0) b=vprobe(1,y); } for(size_t i=z.size();i-->0;) for(int c=z[i].second;c>0;c--) inc(z[i].first); return b; }
int verify(int y){ vs.call++;''')
rp("  for(int rd_=0;rd_<40&&(int)tried.size()<=ALT;rd_++){ int p=plan(y,PLN);",'''  int hb=hintBox(y); if(hb>=0){ nhint++; int hr=boxes[hb].res; if(hr==1&&!KD[hb].empty()&&KD[hb][0].first>=0&&fr[KD[hb][0].first]&&!in(Wm,to[KD[hb][0].first])){ int g=KD[hb][0].first; int c=down(g,0,-1); if(c>=0&&boxes[c].res==0){ vs.made++; nhW++; return solvedW(y,g,c); } if(now()>vend||quitF) return -1; tried.push_back(g); if(c>=0) vs.flL++; build(); closure(y); }
    else if(hr==0){ vector<pair<int,int>> od; for(int g:mv){ dec(g); int c=vprobe(1,to[g]); inc(g); od.push_back({c>=0?0:isN[g]?1:2,g}); } stable_sort(od.begin(),od.end(),[](auto&a,auto&b){return a.first<b.first;}); vector<Ch> cs; bool bad=false; for(size_t i=0;i<od.size();i++){ int g=od[i].second; int c=down(g,(int)i,(int)od.size()); if(c<0){ bad=true; break; } if(boxes[c].res==0){ vs.flW++; vs.made++; return solvedW(y,g,c); } Ch x{}; x.g=g; x.box=c; cs.push_back(x); } if(!bad){ vs.made++; nhL++; return solvedL(y,cs); } if(now()>vend||quitF) return -1; vfM[fk]=VLV; vs.fail++; return -1; } }
  for(int rd_=0;rd_<40&&(int)tried.size()<=ALT;rd_++){ int p=plan(y,PLN);''')
rp("    if(q==-52){",'''    if(q==-60){ int y=rd(); int np=rd(); vector<int> pr(np); for(int&x:pr){ x=rd(); dec(x); } int ns=rd(); vector<vector<int>> sg(ns); for(auto&v:sg){ v.resize(rd()); for(int&g:v) g=rd(); } double sc=0,pl=0; if(scanf("%lf %lf",&sc,&pl)!=2) return 1; vector<pair<int,int>> blk_; for(auto&v:sg) for(int g:v) while(fr[g]){ dec(g); blk_.push_back({g,1}); } vector<int> bc(E,0); for(auto&p:blk_) bc[p.first]++;
      isN.assign(E,0); int b=-1,want=-1; double T0=now(); for(int st=0;st<=ns;st++){ for(int g:NEWG) isN[g]=0; NEWG.clear(); if(st){ for(int g:sg[st-1]){ while(bc[g]>0){ inc(g); bc[g]--; } NEWG.push_back(g); isN[g]=1; } } vt0=now(); vend=vt0+sc; quitF=0; vlast=vt0; PLN=(u64)pl; vs=VS(); nhint=nhW=nhL=0; b=-1; for(VLV=1;b<0&&now()<vend&&!quitF;VLV++,PLN*=3){ vstk.clear(); vfM.clear(); b=verify(y); } size_t v=0; for(int r=0;r<2;r++) for(auto&l:LBS[1][r]) v+=l.id.size(); vprint(true); fprintf(stderr,"## 단계 %d/%d 새 묶음 %zu(%d) %s %.1f초 (모두 %.0f초) 상자 %zu 길잡이 %llu(W%llu L%llu) 조건 %d\\n",st,ns,NEWG.size(),NEWG.empty()?-1:NEWG[0],b<0?"?":boxes[b].res?"W":"L",now()-vt0,now()-T0,v,(unsigned long long)nhint,(unsigned long long)nhW,(unsigned long long)nhL,b<0?0:boxes[b].n); if(b<0) break; if(want>=0&&boxes[b].res!=want){ fprintf(stderr,"## 답이 바뀜\\n"); } want=boxes[b].res; }
      printf("%s id %d %.1f초\\n",b<0?"?":boxes[b].res?"W":"L",b,now()-T0); fflush(stdout); for(int g=0;g<E;g++) while(bc[g]>0){ inc(g); bc[g]--; } for(int i=np-1;i>=0;i--) inc(pr[i]); NEWG.clear(); continue; }
    if(q==-52){''')
rp('else if(s=="GRD") GRD=x;','else if(s=="GRD") GRD=x; else if(s=="HINT") HINT=x;')
open('lp/coreZ.cpp','w').write(s); print('ok8')
s=open('lp/coreZ.cpp').read()
# 7. 막히는 묶음은 다시 막고 뒤로 미룬다
i=s.index("isN.assign(E,0); int b=-1,want=-1;"); j=s.index('      printf("%s id %d %.1f초\\n",b<0?',i)
s=s[:i]+'''isN.assign(E,0); int want=-1,good=-1; double T0=now(); double lim=LT0; auto run=[&](double t){ vt0=now(); vend=min(vt0+t,T0+sc); quitF=0; vlast=vt0; PLN=(u64)pl; vs=VS(); nhint=nhW=nhL=0; int b=-1; for(VLV=1;b<0&&now()<vend&&!quitF&&VLV<4;VLV++,PLN*=3){ vstk.clear(); vfM.clear(); b=verify(y); } return b; }; auto rep=[&](int i,int b,size_t rest){ size_t v=0; for(int r=0;r<2;r++) for(auto&l:LBS[1][r]) v+=l.id.size(); if(LOGF&8) vprint(true); fprintf(stderr,"## 묶음 %d %s %.1f초 (모두 %.0f초, 한도 %.1f) 상자 %zu 길잡이 %llu(W%llu L%llu) 조건 %d 남은 %zu\\n",i,b<0?"?":boxes[b].res?"W":"L",now()-vt0,now()-T0,lim,v,(unsigned long long)nhint,(unsigned long long)nhW,(unsigned long long)nhL,b<0?0:boxes[b].n,rest); };
      int b=run(sc); rep(0,b,ns); if(b>=0){ good=b; want=boxes[b].res; } vector<int> q_(ns); iota(q_.begin(),q_.end(),1); while(b>=0&&!q_.empty()&&now()<T0+sc){ vector<int> q2; bool any=false; for(int i:q_){ if(now()>=T0+sc){ q2.push_back(i); continue; } for(int g:NEWG) isN[g]=0; NEWG.clear(); for(int g:sg[i-1]){ for(int c=0;c<bc[g];c++) inc(g); NEWG.push_back(g); isN[g]=1; } int c=run(lim); rep(i,c,q_.size()); if(c>=0&&boxes[c].res!=want){ fprintf(stderr,"## 답이 바뀜 %d\\n",i); } if(c>=0&&boxes[c].res==want){ any=true; good=c; for(int g:sg[i-1]) bc[g]=0; } else { for(int g:sg[i-1]) for(int k=0;k<bc[g];k++) dec(g); q2.push_back(i); } } q_.swap(q2); fprintf(stderr,"## 한 바퀴 끝 남은 %zu 한도 %.1f 모두 %.0f초\\n",q_.size(),lim,now()-T0); if(!any) lim*=4; } b=good; fprintf(stderr,"## 남은 묶음"); for(int i:q_) fprintf(stderr," %d",i); fprintf(stderr,"\\n");
'''+s[j:]
rp("LOGF=0,GRD=0;","LOGF=0,GRD=0; double LT0=1;")
rp('else if(s=="HINT") HINT=x;','else if(s=="HINT") HINT=x; else if(s=="LT0") LT0=x;')
open('lp/coreZ.cpp','w').write(s); print('ok9')
s=open('lp/coreZ.cpp').read()
# 8. 증명 층 정리: 지금 뿌리 증명에 쓰인 상자만 남긴다(PRN=1: 늘, 2: 두 배 넘으면)
rp("int hintBox(int y){","""int PRN=1; size_t prune(int root,size_t from){ vector<u8> keep(boxes.size(),0); vector<int> st{root}; keep[root]=1; size_t n=0; while(!st.empty()){ int b=st.back(); st.pop_back(); n++; for(auto&k:KD[b]) if(k.second>=0&&!keep[k.second]){ keep[k.second]=1; st.push_back(k.second); } } for(int r=0;r<2;r++) for(auto&l:LBS[1][r]){ size_t j=0; for(size_t i=0;i<l.id.size();i++) if(keep[l.id[i]]||l.id[i]<from){ l.id[j]=l.id[i]; l.w[j]=l.w[i]; j++; } if(j<l.id.size()){ l.id.resize(j); l.w.resize(j); l.built=0; l.vb.clear(); if(j>=96) wlbuild(l); } } return n; }
int hintBox(int y){""")
rp("int c=run(lim); rep(i,c,q_.size());","size_t id0=boxes.size(); int c=run(lim); rep(i,c,q_.size()); if(PRN){ int rt=c>=0&&boxes[c].res==want?c:good; size_t v=0; for(int r=0;r<2;r++) for(auto&l:LBS[1][r]) v+=l.id.size(); if(PRN==1||v>lastKeep*PRN){ lastKeep=max<size_t>(prune(rt,PRN==3?id0:0),500); } }")
rp("int want=-1,good=-1;","int want=-1,good=-1; size_t lastKeep=500;")
rp("fprintf(stderr,\"## 한 바퀴 끝 남은 %zu 한도 %.1f 모두 %.0f초\\n\",q_.size(),lim,now()-T0);","fprintf(stderr,\"## 한 바퀴 끝 남은 %zu 한도 %.1f 모두 %.0f초 뿌리 증명 %zu\\n\",q_.size(),lim,now()-T0,prune(good,1ull<<60));")
rp('else if(s=="LT0") LT0=x;','else if(s=="LT0") LT0=x; else if(s=="PRN") PRN=x;')
open('lp/coreZ.cpp','w').write(s); print('ok10')
s=open('lp/coreZ.cpp').read()
# 9. 첫 단계(막은 판)는 보통 탐색으로 바로 푼다(S0=1). 정리할 때 뿌리에서 닿는 상자만 센다
rp("int b=run(sc); rep(0,b,ns);","int b=-1; vt0=now(); if(S0){ Mode m1(1); double ol=0; tend=now()+S0; stopf=false; rstf=false; nodeStop=~0ull; clearT(); V R; int om=LEMMA; if(S0L>=0) LEMMA=S0L; solve(y,R); LEMMA=om; stopf=false; b=R.box; clearT(); if(b>=0) lastKeep=max<size_t>(500,prune(b,0)); } if(b<0) b=run(sc); rep(0,b,ns);")
rp("double LT0=1;","double LT0=1,S0=0; int S0L=-1;")
rp('else if(s=="PRN") PRN=x;','else if(s=="PRN") PRN=x; else if(s=="S0") S0=x; else if(s=="S0L") S0L=x;')
open('lp/coreZ.cpp','w').write(s); print('ok11')
s=open('lp/coreZ.cpp').read()
# 10. 짐작이 이긴다고 했는데 쓸 수가 없으면 모든 수를 직접 확인해 답을 정한다
i=s.index("if(g<0){ if(LOGF>1){"); j=s.index("int c=down(g,(int)tried.size(),-1);",i)
s=s[:i]+'''if(g<0){ vs.full++; vector<pair<int,int>> od; for(int q:mv) od.push_back({omact(to[q])?1:0,q}); stable_sort(od.begin(),od.end(),[](auto&a,auto&b){return a.first<b.first;}); vector<Ch> cs; bool bad=false; for(size_t i=0;i<od.size();i++){ int q=od[i].second; int c; if(was(q)){ dec(q); c=vprobe(1,to[q]); if(c<0) c=vprobe(0,to[q]); inc(q); } else c=down(q,(int)i,(int)od.size()); if(c<0){ bad=true; if(now()>vend||quitF) break; continue; } if(boxes[c].res==0){ vs.made++; return solvedW(y,q,c); } Ch x{}; x.g=q; x.box=c; cs.push_back(x); }
          if(!bad){ vs.flW++; killAt(y,1); vs.made++; return solvedL(y,cs); } if(LOGF>1){ fprintf(stderr,"수없음 %d 깊이 %zu 상자크기 %d 수 %zu :",y,vstk.size(),(int)KD[p].size(),mv.size()); for(auto&a:vstk) fprintf(stderr," %d",a[0]); fprintf(stderr,"\\n"); } break; } }
      '''+s[j:]
rp("alt=0,kill=0;","alt=0,kill=0,full=0;")
rp("if(now()>vend||quitF) return -1; vfM[fk]=VLV; vs.fail++; return -1; } }","if(now()>vend||quitF) return -1; if(HINT==2){ vfM[fk]=VLV; vs.fail++; return -1; } build(); closure(y); } }")
open('lp/coreZ.cpp','w').write(s); print('ok12')
s=open('lp/coreZ.cpp').read()
# 11. 짐작 없이 바로 푸는 탐색을 먼저(DN 마디까지). 두 층이 전이표를 함께 쓰지 않게 열쇠를 가른다
rp("inline u64 keyOf(int cur){ u64 k=ZV[cur];","inline u64 keyOf(int cur){ u64 k=ZV[cur]^(MD?0ull:0x9E3779B97F4A7C15ull);")
rp("int hintBox(int y){","""u64 DN=0,ndir=0,ndirS=0; double tdir=0; int direct1(int y,u64 lim){ Mode m(1); if(T.n>MAXTT*0.3) clearT(); double t0=now(); ndir++; build(); u64 k=0; int mb=0; int b=evalPos(y,k,mb); if(b<0){ nodeStop=nodes+lim; stopf=false; rstf=false; tend=vend; V R; mid(y,INF,INF,R,k,0); stopf=false; rstf=false; nodeStop=~0ull; b=R.box; } if(b>=0) ndirS++; tdir+=now()-t0; return b; }
int hintBox(int y){""")
rp("  for(int rd_=0;rd_<40&&(int)tried.size()<=ALT;rd_++){ int p=plan(y,PLN);","  if(DN&&hb<0){ int b=direct1(y,DN); if(b>=0) return b; if(now()>vend||quitF) return -1; build(); closure(y); }\n  for(int rd_=0;rd_<40&&(int)tried.size()<=ALT;rd_++){ int p=plan(y,PLN);")
rp('else if(s=="LT0") LT0=x;','else if(s=="LT0") LT0=x; else if(s=="DN") DN=x;')
rp('조건 %d 남은 %zu\\n",i,','조건 %d 남은 %zu 바로 %llu/%llu %.1f초\\n",i,')
rp("b<0?0:boxes[b].n,rest); };","b<0?0:boxes[b].n,rest,(unsigned long long)ndirS,(unsigned long long)ndir,tdir); ndir=ndirS=0; tdir=0; };")
open('lp/coreZ.cpp','w').write(s); print('ok13')
s=open('lp/coreZ.cpp').read()
# 12. 계단 속 계단(NST): 길잡이가 없는 새 자리는 살아 있는 막을 단어를 모두 막고 푼 뒤 차례로 되살린다
rp("vector<int> NEWG; vector<u8> isN;","vector<int> ALLB; vector<vector<int>> NWS; int NST=0,NN=0; u64 nnest=0,nestok=0; int nestm=0; vector<int> NEWG; vector<u8> isN; int verify(int y); int hintBox(int y);")
rp("int hintBox(int y){ if(NEWG.empty()||!HINT) return -1;","""void setN(const vector<int>&v){ for(int g:NEWG) isN[g]=0; NEWG=v; for(int g:NEWG) isN[g]=1; }
size_t pruneFrom(int root,size_t id0){ unordered_set<int> keep; vector<int> st; if(root>=(int)id0){ st.push_back(root); keep.insert(root); } while(!st.empty()){ int b=st.back(); st.pop_back(); for(auto&k:KD[b]) if(k.second>=(int)id0&&keep.insert(k.second).second) st.push_back(k.second); } for(int r=0;r<2;r++) for(auto&l:LBS[1][r]){ if(l.id.empty()||l.id.back()<id0) continue; size_t j=0; for(size_t i=0;i<l.id.size();i++) if(l.id[i]<id0||keep.count(l.id[i])){ l.id[j]=l.id[i]; l.w[j]=l.w[i]; j++; } if(j<l.id.size()){ l.id.resize(j); l.w.resize(j); l.built=0; l.vb.clear(); if(j>=96) wlbuild(l); } } return keep.size(); }
int nest(int y){ vector<pair<int,int>> L; for(int g:ALLB) if(fr[g]) L.push_back({g,fr[g]}); if(L.empty()) return -1; nnest++; nestd++; nestm=max(nestm,nestd); size_t id0=boxes.size(); NWS.push_back(NEWG); for(auto&p:L) for(int c=0;c<p.second;c++) dec(p.first);
  setN({}); NN=1; int b=verify(y); size_t i=0; if(b>=0) for(;i<L.size();){ int g=L[i].first; for(int c=0;c<L[i].second;c++) inc(g); i++; if(ok(boxes[b])) continue; setN({g}); NN=1; b=verify(y); if(b<0) break; }
  for(;i<L.size();i++) for(int c=0;c<L[i].second;c++) inc(L[i].first); setN(NWS.back()); NWS.pop_back(); nestd--; if(b>=0){ nestok++; if(PRN) pruneFrom(b,id0); } NN=0; return b; }
int hintBox(int y){ if(NEWG.empty()||!HINT) return -1;""")
rp("int verify(int y){ vs.call++;","int verify(int y){ int nn=NN; NN=0; vs.call++;")
rp("if(b>=0) return b; if(now()>vend||quitF) return -1; build(); closure(y); }\n","if(b>=0) return b; if(now()>vend||quitF) return -1; if(NST&&!nn){ b=nest(y); if(b>=0) return b; if(now()>vend||quitF) return -1; } build(); closure(y); }\n")
rp("isN.assign(E,0); int want=-1,good=-1;","isN.assign(E,0); ALLB.clear(); for(auto&v:sg) for(int g:v) ALLB.push_back(g); int want=-1,good=-1;")
rp("바로 %llu/%llu %.1f초\\n\",i,","바로 %llu/%llu %.1f초 속계단 %llu/%llu 깊이 %d\\n\",i,")
rp("(unsigned long long)ndirS,(unsigned long long)ndir,tdir); ndir=ndirS=0; tdir=0; };","(unsigned long long)ndirS,(unsigned long long)ndir,tdir,(unsigned long long)nestok,(unsigned long long)nnest,nestm); ndir=ndirS=0; tdir=0; nnest=nestok=0; nestm=0; };")
rp("LOGF=0,GRD=0;","LOGF=0,GRD=0,nestd=0;")
rp('else if(s=="DN") DN=x;','else if(s=="DN") DN=x; else if(s=="NST") NST=x;')
rp("쓸기 %.1f초 메모리 %zuM 깊이 %zu/%d :\",","쓸기 %.1f초 메모리 %zuM 속 %d 깊이 %zu/%d :\",")
rp("pool.own()*4>>20,vstk.size(),vmaxd);","pool.own()*4>>20,nestd,vstk.size(),vmaxd);")
open('lp/coreZ.cpp','w').write(s); print('ok14')
s=open('lp/coreZ.cpp').read()
# 13. 줄이기: 지금 증명을 길잡이로만 두고 처음부터 다시 엮는다. 이미 만든 상자로 가는 수를 먼저 쓰므로 겹침이 늘어 작아진다
rp("int hintBox(int y){ if(NEWG.empty()||!HINT) return -1;","""vector<WL> HLB[2]; int SHM=0; size_t nshr=0; double tshr=0;
int hintBox(int y){ if(SHM){ int b=probe1<false>(HLB[0][y]); if(b<0) b=probe1<false>(HLB[1][y]); return b; } if(NEWG.empty()||!HINT) return -1;""")
rp("""    if(q==-60){""","""    auto shrinkP=[&](int y,int root,size_t n0,int tries,double tmax)->pair<int,size_t>{ double t0=now(); int sv1=VRND; pair<int,size_t> best{root,n0}; int bad=0; for(int k=0;k<tries&&bad<2&&now()-t0<tmax;k++){ for(int r=0;r<2;r++){ HLB[r]=LBS[1][r]; for(auto&l:LBS[1][r]) l=WL(); } vector<int> nw; nw.swap(NEWG); VRND=k>0; SHM=1; vend=now()+60; quitF=0; vfM.clear(); vstk.clear(); int b=verify(y); SHM=0; NEWG.swap(nw); size_t n=b>=0?prune(b,0):~0ull; nshr++; if(b>=0&&boxes[b].res==boxes[root].res&&n<best.second){ bad=n>best.second*0.97; best={b,n}; } else { bad++; for(int r=0;r<2;r++) LBS[1][r].swap(HLB[r]); } } VRND=sv1; for(int r=0;r<2;r++) HLB[r].clear(); tshr+=now()-t0; return best; };
    if(q==-60){""")
rp("if(PRN==1||v>lastKeep*PRN){ lastKeep=max<size_t>(prune(rt,PRN==3?id0:0),500); } }","if(PRN==1||v>lastKeep*PRN){ lastKeep=max<size_t>(prune(rt,PRN==3?id0:0),500); } if(SHRK>0&&c>=0&&boxes[c].res==want&&lastKeep>shr0*SHRK){ size_t a=lastKeep; auto p=shrinkP(y,c,lastKeep,SHRT,30); c=p.first; lastKeep=p.second; shr0=lastKeep; fprintf(stderr,\"## 줄이기 %zu → %zu %.1f초\\n\",a,lastKeep,tshr); tshr=0; } }")
rp("int want=-1,good=-1; size_t lastKeep=500;","int want=-1,good=-1; size_t lastKeep=500,shr0=500;")
rp("LOGF=0,GRD=0,nestd=0;","LOGF=0,GRD=0,nestd=0,SHRT=4; double SHRK=0;")
rp('else if(s=="NST") NST=x;','else if(s=="NST") NST=x; else if(s=="SHRK") SHRK=x; else if(s=="SHRT") SHRT=x;')
# killAt: 표식 훑기로
rp("for(size_t i=0;i<L.id.size();i++){ Box&b=boxes[L.id[i]]; if(!b.dead&&ok(b)){ b.dead=1; vs.kill++; needSw=true; } }","if(L.id.empty()) return; while(true){ int id=probe1<false>(L); if(id<0) break; boxes[id].dead=1; vs.kill++; needSw=true; }")
open('lp/coreZ.cpp','w').write(s); print('ok15')
s=open('lp/coreZ.cpp').read()
rp("if(b<0) b=probe1<false>(HLB[1][y]); return b; }","if(b<0) b=probe1<false>(HLB[1][y]); if(b>=0) return b; }")
s=s.replace("vector<WL> HLB[2]; int SHM=0;","int SHM=0;"); rp("bool BADP=false;","vector<WL> HLB[2]; bool BADP=false;")
rp("for(auto&l:LBS[md][r]) for(u32 id:l.id) K(id);","for(auto&l:LBS[md][r]) for(u32 id:l.id) K(id); for(int r=0;r<2;r++) for(auto&l:HLB[r]) for(u32 id:l.id) K(id);")
open('lp/coreZ.cpp','w').write(s); print('ok16')
s=open('lp/coreZ.cpp').read()
# 14. 나눠 풀기(PAR): 길잡이를 따라 훑으며 새로 풀 자리만 모으고, 자리마다 갈라진 프로그램(fork)이 풀어 상자를 돌려준다
rp("int nest(int y){",r'''int PAR=0; int*TOK=nullptr; u64 njob=0,nfork=0,ncov=0; int VQ=0; double tcol=0,twait=0;
struct Job{ vector<int> p; int y; }; vector<Job> JB; unordered_set<u64> jseen; unordered_set<int> hbseen; vector<int> cpath; int vstepd=0;
int collect(int y){ Mode md(1); if(now()>vend||quitF) return -2; int b=vprobe(0,y); if(b<0) b=vprobe(1,y); if(b>=0) return b; build(); int r=closure(y); if(r){ int r2=norm(NX,y); if(r2) return staticBox(NX,y,r2); }
  vector<int> mv; for(int g:outE[y]) if(al[g]&&!in(Wm,to[g])) mv.push_back(g); for(int g:mv){ dec(g); int c=vprobe(0,to[g]); inc(g); if(c>=0) return solvedW(y,g,c); }
  int hb=hintBox(y); auto job=[&]{ if(jseen.insert(stKey(y)).second) JB.push_back({cpath,y}); return -2; }; if(hb<0) return job(); if(hbseen.count(hb)) return -2;
  auto go=[&](int g){ cpath.push_back(g); dec(g); int c=collect(to[g]); inc(g); cpath.pop_back(); return c; };
  if(boxes[hb].res==1){ if(KD[hb].empty()||KD[hb][0].first<0||!fr[KD[hb][0].first]) return cpath.empty()?-2:job(); int g=KD[hb][0].first; int c=go(g); if(c>=0&&boxes[c].res==0) return solvedW(y,g,c); hbseen.insert(hb); return -2; }
  vector<pair<int,int>> od; for(int g:mv) od.push_back({isN[g]?0:1,g}); stable_sort(od.begin(),od.end(),[](auto&a,auto&b){return a.first<b.first;}); vector<Ch> cs; bool pend=false; for(auto&o:od){ int g=o.second; int c=go(g); if(c<0){ pend=true; continue; } if(boxes[c].res==0) return solvedW(y,g,c); Ch x{}; x.g=g; x.box=c; cs.push_back(x); } if(!pend) return solvedL(y,cs); hbseen.insert(hb); return -2; }
void dagOut(int b,size_t base,const char*fn){ vector<int> ids,st; unordered_set<int> seen; if(b>=(int)base){ st.push_back(b); seen.insert(b); } while(!st.empty()){ int x=st.back(); st.pop_back(); ids.push_back(x); for(auto&k:KD[x]) if(k.first>=0&&k.second>=(int)base&&seen.insert(k.second).second) st.push_back(k.second); } sort(ids.begin(),ids.end()); FILE*f=fopen(fn,"wb"); auto W4=[&](int v){ fwrite(&v,4,1,f); }; W4(b); W4(ids.size()); for(int x:ids){ Box&B=boxes[x]; W4(x); W4(BY[x]); W4(B.res); W4(B.n); fwrite(&pool[B.off],sizeof(C),B.n,f); W4(KD[x].size()); for(auto&k:KD[x]){ W4(k.first); W4(k.second); } } fclose(f); }
int dagIn(size_t base,const char*fn){ FILE*f=fopen(fn,"rb"); if(!f) return -1; auto R4=[&](){ int v=-1; if(fread(&v,4,1,f)!=1) v=-1; return v; }; int b=R4(),n=R4(); if(b<0){ fclose(f); return -1; } unordered_map<int,int> mp; for(int i=0;i<n;i++){ int x=R4(); int y=R4(),r=R4(),k=R4(); Box B; B.off=pool.size(); B.n=k; B.res=r; B.dead=0; vector<C> cv(k); if(k&&fread(cv.data(),sizeof(C),k,f)!=(size_t)k){ fclose(f); return -1; } pool.insert(pool.end(),cv.begin(),cv.end()); int m=R4(); vector<pair<int,int>> kd(m); for(auto&q:kd){ q.first=R4(); q.second=R4(); if(q.first>=0&&q.second>=(int)base) q.second=mp.at(q.second); } int id=boxes.size(); mp[x]=id; boxes.push_back(B); LAY.resize(id,1); LAY.push_back(1); act.push_back(AINC*0.5f); pin.push_back(0); DS.push_back(255); KD.push_back(kd); BY.push_back(y); wlpush(LBS[1][r][y],k?pk(pool[B.off]):0xff000000u,id); } fclose(f); return b>=(int)base?mp.at(b):b; }
bool covered(const Job&j){ for(int g:j.p) dec(g); bool c=vprobe(0,j.y)>=0||vprobe(1,j.y)>=0; for(size_t i=j.p.size();i-->0;) inc(j.p[i]); return c; }
int doJob(const Job&j){ for(int g:j.p) dec(g); int b=verify(j.y); for(size_t i=j.p.size();i-->0;) inc(j.p[i]); return b; }
int runJobs(vector<Job>&J){ struct Kid{ pid_t p; size_t base; string fn; }; vector<Kid> K; int good=0; size_t a=0,z=J.size(); auto reap=[&](bool wait){ for(size_t i=0;i<K.size();){ int st; pid_t r=waitpid(K[i].p,&st,wait?0:WNOHANG); if(r==K[i].p){ __atomic_add_fetch(TOK,1,__ATOMIC_SEQ_CST); int b=dagIn(K[i].base,K[i].fn.c_str()); unlink(K[i].fn.c_str()); if(b>=0) good++; K.erase(K.begin()+i); } else i++; } };
  auto spawn=[&](const Job&j){ int t=__atomic_sub_fetch(TOK,1,__ATOMIC_SEQ_CST); if(t<0){ __atomic_add_fetch(TOK,1,__ATOMIC_SEQ_CST); return false; } static int ser=0; string fn="/dev/shm/cz_"+to_string(getpid())+"_"+to_string(ser++); size_t base=boxes.size(); fflush(stderr); fflush(stdout); pid_t p=fork(); if(p<0){ __atomic_add_fetch(TOK,1,__ATOMIC_SEQ_CST); return false; } if(p==0){ prctl(PR_SET_PDEATHSIG,SIGKILL); VQ=1; int b=doJob(j); dagOut(b,base,fn.c_str()); _exit(0); } nfork++; K.push_back({p,base,fn}); return true; };
  while(a<z&&now()<vend&&!quitF){ reap(false); if(covered(J[a])){ a++; ncov++; continue; } while(z>a+1){ if(covered(J[z-1])){ z--; ncov++; continue; } if(!spawn(J[z-1])) break; z--; } njob++; if(doJob(J[a])>=0) good++; a++; }
  double t0=now(); reap(true); twait+=now()-t0; return good; }
int vstep(int y){ if(!PAR){ NN=1; return verify(y); } for(int rd=0;rd<60&&now()<vend&&!quitF;rd++){ double t0=now(); auto ob=std::move(JB); auto os=std::move(jseen); auto oh=std::move(hbseen); auto oc=std::move(cpath); JB.clear(); jseen.clear(); hbseen.clear(); cpath.clear(); int b=collect(y); vector<Job> J=std::move(JB); JB=std::move(ob); jseen=std::move(os); hbseen=std::move(oh); cpath=std::move(oc); tcol+=now()-t0; if(b>=0) return b; if(J.empty()) break; if(!runJobs(J)) break; } NN=1; return verify(y); }
int nest(int y){''')
rp("setN({g}); NN=1; b=verify(y); if(b<0) break; }","setN({g}); b=vstep(y); if(b<0) break; }")
rp("vstk.clear(); vfM.clear(); b=verify(y); } return b; };","vstk.clear(); vfM.clear(); b=VLV==1?vstep(y):verify(y); } return b; };")
rp("if((vs.call&63)==0){ vprint();","if((vs.call&63)==0){ if(!VQ) vprint();")
rp("속계단 %llu/%llu 깊이 %d\\n\",i,","속계단 %llu/%llu 깊이 %d 일감 %llu 갈래 %llu 덮임 %llu 훑기 %.1f초 기다림 %.1f초\\n\",i,")
rp("(unsigned long long)nnest,nestm);","(unsigned long long)nnest,nestm,(unsigned long long)njob,(unsigned long long)nfork,(unsigned long long)ncov,tcol,twait); njob=nfork=ncov=0; tcol=twait=0;")
rp('else if(s=="NST") NST=x;','else if(s=="NST") NST=x; else if(s=="PAR"){ PAR=x; TOK=(int*)mmap(0,4096,PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS,-1,0); *TOK=PAR-1; }')
s=s.replace('#include <bits/stdc++.h>','#include <bits/stdc++.h>\n#include <sys/wait.h>\n#include <sys/prctl.h>',1)
open('lp/coreZ.cpp','w').write(s); print('ok17')
s=open('lp/coreZ.cpp').read()
# 15. 일감을 이웃한 묶음으로 나눠 준다. 갈래마다 정한 시간(SLC)만큼 풀고 한꺼번에 돌려준다
rp("int runJobs(vector<Job>&J){",r'''double SLC=2; void dagOutM(const vector<array<int,2>>&R,size_t base,const char*fn){ vector<int> ids,st; unordered_set<int> seen; for(auto&r:R){ int b=r[1]; if(b>=(int)base&&seen.insert(b).second) st.push_back(b); } while(!st.empty()){ int x=st.back(); st.pop_back(); ids.push_back(x); for(auto&k:KD[x]) if(k.first>=0&&k.second>=(int)base&&seen.insert(k.second).second) st.push_back(k.second); } sort(ids.begin(),ids.end()); FILE*f=fopen(fn,"wb"); if(!f) return; auto W4=[&](int v){ fwrite(&v,4,1,f); }; W4(R.size()); for(auto&r:R){ W4(r[0]); W4(r[1]); } W4(ids.size()); for(int x:ids){ Box&B=boxes[x]; W4(x); W4(BY[x]); W4(B.res); W4(B.n); fwrite(&pool[B.off],sizeof(C),B.n,f); W4(KD[x].size()); for(auto&k:KD[x]){ W4(k.first); W4(k.second); } } W4(0x5A5A); fclose(f); }
bool dagInM(size_t base,const char*fn,vector<array<int,2>>&R){ FILE*f=fopen(fn,"rb"); if(!f) return false; bool good=true; auto R4=[&](){ int v=-1; if(fread(&v,4,1,f)!=1){ good=false; v=0; } return v; }; int m0=R4(); for(int i=0;i<m0&&good;i++){ int a=R4(),b=R4(); R.push_back({a,b}); } int n=R4(); unordered_map<int,int> mp; for(int i=0;i<n&&good;i++){ int x=R4(); int y=R4(),r=R4(),k=R4(); Box B; B.off=pool.size(); B.n=k; B.res=r; B.dead=0; vector<C> cv(k); if(k&&fread(cv.data(),sizeof(C),k,f)!=(size_t)k) good=false; int m=R4(); vector<pair<int,int>> kd(m); for(auto&q:kd){ q.first=R4(); q.second=R4(); if(q.first>=0&&q.second>=(int)base){ auto it=mp.find(q.second); if(it==mp.end()) good=false; else q.second=it->second; } } if(!good) break; pool.insert(pool.end(),cv.begin(),cv.end()); int id=boxes.size(); mp[x]=id; boxes.push_back(B); LAY.resize(id,1); LAY.push_back(1); act.push_back(AINC*0.5f); pin.push_back(0); DS.push_back(255); KD.push_back(kd); BY.push_back(y); wlpush(LBS[1][r][y],k?pk(pool[B.off]):0xff000000u,id); } if(good&&R4()!=0x5A5A) good=false; fclose(f); return good; }
int runJobsB(vector<Job>&J){ int good=0; vector<u8> done(J.size(),0); static int ser=0; while(now()<vend&&!quitF){ vector<int> q; for(size_t i=0;i<J.size();i++) if(!done[i]){ if(covered(J[i])){ done[i]=1; ncov++; } else q.push_back(i); } if(q.empty()) break; int k=1; while(k<PAR&&(int)q.size()>=2*(k+1)){ int t=__atomic_sub_fetch(TOK,1,__ATOMIC_SEQ_CST); if(t<0){ __atomic_add_fetch(TOK,1,__ATOMIC_SEQ_CST); break; } k++; }
    size_t base=boxes.size(); vector<pair<pid_t,string>> K; auto work=[&](int c,vector<array<int,2>>&R){ double t0=now(); size_t a=q.size()*c/k,z=q.size()*(c+1)/k; for(size_t i=a;i<z;i++){ if(i>a&&k>1&&now()-t0>SLC) break; if(now()>vend||quitF) break; if(i>a&&covered(J[q[i]])) continue; int b=doJob(J[q[i]]); R.push_back({q[i],b}); } };
    if(k>1){ fflush(stderr); fflush(stdout); } int kk=k; for(int c=1;c<kk;c++){ string fn="/dev/shm/cz_"+to_string(getpid())+"_"+to_string(ser++); pid_t p=fork(); if(p==0){ prctl(PR_SET_PDEATHSIG,SIGKILL); VQ=1; vector<array<int,2>> R; work(c,R); dagOutM(R,base,fn.c_str()); _exit(0); } if(p<0){ __atomic_add_fetch(TOK,1,__ATOMIC_SEQ_CST); continue; } nfork++; K.push_back({p,fn}); }
    vector<array<int,2>> R; work(0,R); njob+=R.size(); double t0=now(); for(auto&x:K){ int st; waitpid(x.first,&st,0); __atomic_add_fetch(TOK,1,__ATOMIC_SEQ_CST); vector<array<int,2>> R2; if(dagInM(base,x.second.c_str(),R2)){ njob+=R2.size(); for(auto&r:R2) R.push_back(r); } unlink(x.second.c_str()); } twait+=now()-t0; for(auto&r:R){ done[r[0]]=1; if(r[1]>=0) good++; } if(R.empty()) break; } return good; }
int runJobs(vector<Job>&J){''')
rp("if(!runJobs(J)) break; }","if(!runJobsB(J)) break; }")
rp('else if(s=="NST") NST=x;','else if(s=="NST") NST=x; else if(s=="SLC") SLC=x;')
open('lp/coreZ.cpp','w').write(s); print('ok18')
s=open('lp/coreZ.cpp').read()
# 16. 고친 결함: 증명 층이 들고 있는 상자를 정리(hardGC)가 지워 조건이 빈 거짓 상자가 생길 수 있었다. 들고 있는 상자를 HOLD로 지킨다
rp("vector<WL> HLB[2]; bool BADP=false;","vector<WL> HLB[2]; vector<int> HOLD; size_t LIVE1=200000; struct Hold{ size_t n; Hold(){ n=HOLD.size(); } ~Hold(){ HOLD.resize(n); } }; bool BADP=false;")
rp("for(int r=0;r<2;r++) for(auto&l:HLB[r]) for(u32 id:l.id) K(id);","for(int r=0;r<2;r++) for(auto&l:HLB[r]) for(u32 id:l.id) K(id); for(int id:HOLD) K(id);")
rp("if(liveN>LIVE) softGC(LIVE*0.6);","{ size_t lv=MD?LIVE1:LIVE; if(liveN>lv) softGC(lv*0.6); }")
rp("int verify(int y){ int nn=NN; NN=0; vs.call++;","int verify(int y){ int nn=NN; NN=0; Hold hold_; vs.call++;")
rp("inc(g); vstk.pop_back(); return c; };","inc(g); vstk.pop_back(); if(c>=0) HOLD.push_back(c); return c; };")
rp("int collect(int y){ Mode md(1);","int collect(int y){ Mode md(1); Hold hold_;")
rp("int c=collect(to[g]); inc(g); cpath.pop_back(); return c; };","int c=collect(to[g]); inc(g); cpath.pop_back(); if(c>=0) HOLD.push_back(c); return c; };")
rp("if(L.empty()) return -1; nnest++;","if(L.empty()) return -1; Hold hold_; nnest++;")
rp("setN({}); NN=1; int b=verify(y); size_t i=0;","setN({}); NN=1; int b=verify(y); if(b>=0) HOLD.push_back(b); size_t i=0;")
rp("setN({g}); b=vstep(y); if(b<0) break; }","setN({g}); b=vstep(y); if(b<0) break; HOLD.push_back(b); }")
rp("int runJobsB(vector<Job>&J){ int good=0;","int runJobsB(vector<Job>&J){ Hold hold_; int good=0;")
rp("int b=doJob(J[q[i]]); R.push_back({q[i],b}); }","int b=doJob(J[q[i]]); if(b>=0) HOLD.push_back(b); R.push_back({q[i],b}); }")
rp("for(auto&r:R2) R.push_back(r); }","for(auto&r:R2){ if(r[1]>=0&&r[1]>=(int)base){ auto it=lastMap.find(r[1]); r[1]=it==lastMap.end()?-1:it->second; } if(r[1]>=0) HOLD.push_back(r[1]); R.push_back(r); } }")
rp("bool dagInM(size_t base,","unordered_map<int,int> lastMap; bool dagInM(size_t base,")
rp("if(good&&R4()!=0x5A5A) good=false; fclose(f); return good; }","if(good&&R4()!=0x5A5A) good=false; fclose(f); lastMap.swap(mp); return good; }")
rp("int hb=hintBox(y); if(hb>=0){ nhint++;","int hb=hintBox(y); if(hb>=0){ HOLD.push_back(hb); nhint++;")
rp("nshr++; if(b>=0&&","nshr++; if(b>=0) HOLD.push_back(b); if(b>=0&&")
# 뿌리 증명 상자는 활동값을 높여 목록에서 밀려나지 않게 한다
rp("keep[k.second]=1; st.push_back(k.second); } } for(int r=0;r<2;r++) for(auto&l:LBS[1][r]){","keep[k.second]=1; st.push_back(k.second); } } for(size_t i=0;i<keep.size();i++) if(keep[i]) act[i]=AINC*1e6f; LIVE1=max<size_t>(200000,3*n); for(int r=0;r<2;r++) for(auto&l:LBS[1][r]){")
rp("rep(0,b,ns); if(b>=0){ good=b;","rep(0,b,ns); if(b>=0){ HOLD.push_back(b); good=b;")
rp("if(c>=0&&boxes[c].res==want){ any=true; good=c;","if(c>=0&&boxes[c].res==want){ any=true; good=c; HOLD.assign(1,good);")
rp("{ int rt=c>=0&&boxes[c].res==want?c:good;","{ if(c>=0) HOLD.push_back(c); int rt=c>=0&&boxes[c].res==want?c:good;")
# 검사: 지워진 상자나 짐작 층 상자를 증명에 쓰려 하면 바로 멈춘다
rp("int store(int y,int res){ nstore++;","int store(int y,int res){ if(MD==1) for(auto&k:CM) if(k.first>=0&&(boxes[k.second].dead||LAY[k.second]!=1)){ fprintf(stderr,\"!! 지워졌거나 짐작 층인 상자 %d\\n\",k.second); abort(); } nstore++;")
open('lp/coreZ.cpp','w').write(s); print('ok19')
s=open('lp/coreZ.cpp').read()
rp("for(int rd=0;rd<60&&now()<vend&&!quitF;rd++){ double t0=now(); auto ob","for(int rd=0;rd<RDM&&now()<vend&&!quitF;rd++){ double t0=now(); auto ob")
rp("double SLC=2;","double SLC=2; ",1); rp("int PAR=0;","int PAR=0,RDM=2;")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="RDM") RDM=x;')
rp("if(SHRK>0&&c>=0","if(c>=0) fprintf(stderr,\"## 뿌리 %zu\\n\",lastKeep); if(SHRK>0&&c>=0")
open('lp/coreZ.cpp','w').write(s); print('ok20')
s=open('lp/coreZ.cpp').read()
# 17. 경주(RACE): 잠깐(RQ초) 풀어 보고 안 되면 설정이 다른 K개로 갈라져 풀고, 먼저 끝난 때의 (1+RG)배까지 기다려 가장 작은 증명을 가진 쪽이 이어 간다
rp("int nest(int y){",r'''int RACE=0; double RQ=1.5,RG=0.3,RMEM=9000; struct RaceS{ volatile int go,win; volatile int done[16]; volatile long long sz[16]; }; RaceS*RC=nullptr; int raceK=-1; u64 raceN=0; int rwin[16]={0};
template<class F,class P> int racerun(F&run,double lim,P&cnt){ raceK=-1; if(RACE<2) return run(lim); int c=run(min(lim,RQ)); if(c>=0||lim<=RQ||quitF) return c; if(!RC) RC=(RaceS*)mmap(0,4096,PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS,-1,0); long pg=0,rs=0; if(FILE*f=fopen("/proc/self/statm","r")){ if(fscanf(f,"%ld %ld",&pg,&rs)!=2) rs=0; fclose(f); } double mb=rs*4096.0/1e6; int K=max(2,min(RACE,(int)(RMEM/max(mb,1.0)))); memset((void*)RC,0,sizeof(RaceS)); fflush(stderr); fflush(stdout); double t0=now(); raceN++; vector<pid_t> kid(K,0);
  for(int k=0;k<K;k++){ pid_t p=fork(); if(p==0){ static const int nz[8]={-1,6,10,3,2,8,14,1}; static const int dn[8]={-1,10000,30000,100000,5000,30000,10000,60000}; int vq=VQ; int n0=noise; auto s0=seed; int d0=DN; if(k){ VQ=1; noise=nz[k%8]; DN=dn[k%8]; } seed=s0+raceN*101+k*7919; int b=run(lim); long long n=b>=0?(long long)cnt(b):0; VQ=vq; noise=n0; seed=s0; DN=d0; RC->sz[k]=n; __sync_synchronize(); RC->done[k]=b>=0?1:-1; while(!RC->go) usleep(5000); if(RC->win!=k) _exit(0); raceK=k; rwin[k]++; return b; } kid[k]=p; }
  double t1=-1; int win=-1; while(true){ usleep(20000); int st; for(int k=0;k<K;k++) if(kid[k]>0){ pid_t r=waitpid(kid[k],&st,WNOHANG); if(r==kid[k]){ kid[k]=0; if(RC->done[k]!=0||true) RC->done[k]=-1; } } int nd=0,ng=0; for(int k=0;k<K;k++){ if(RC->done[k]) nd++; if(RC->done[k]==1) ng++; } if(ng&&t1<0) t1=now()-t0; if(nd==K||(t1>=0&&now()-t0>t1*(1+RG))){ for(int k=0;k<K;k++) if(RC->done[k]==1&&(win<0||RC->sz[k]<RC->sz[win])) win=k; break; } }
  for(int k=0;k<K;k++) if(k!=win&&kid[k]>0){ kill(kid[k],SIGKILL); int st; waitpid(kid[k],&st,0); } if(win<0) return -1; RC->win=win; __sync_synchronize(); RC->go=1; _exit(0); }
int nest(int y){''')
rp("int c=run(lim); rep(i,c,q_.size());","auto cntf=[&](int b){ return prune(b,1ull<<60); }; int c=racerun(run,lim,cntf); rep(i,c,q_.size()); if(raceK>=0) fprintf(stderr,\"## 경주 %d (이긴 횟수 %d %d %d %d)\\n\",raceK,rwin[0],rwin[1],rwin[2],rwin[3]);")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="RACE") RACE=x; else if(s=="RQ") RQ=x; else if(s=="RG") RG=x; else if(s=="RMEM") RMEM=x;')
open('lp/coreZ.cpp','w').write(s); print('ok21')
s=open('lp/coreZ.cpp').read()
# 18. 중간 저장과 이어 하기: CKN 파일에 뿌리 증명과 남은 단계를 적고, "-61 파일"로 읽어 이어 간다. 이름.ctl 파일이 있으면 단계마다 설정을 다시 읽는다
rp("int RACE=0;",'''string CKN; int RSM=-1; double ckT=0,CKS=20; void ckSave(int root,const vector<int>&rest){ if(CKN.empty()) return; string t=CKN+".tmp"; dagOutM({{0,root}},0,t.c_str()); rename(t.c_str(),CKN.c_str()); FILE*f=fopen((CKN+".rest").c_str(),"w"); if(f){ for(int i:rest) fprintf(f,"%d\\n",i); fclose(f); } ckT=now(); }
int RACE=0;''')
rp("if(q==-60){",'''if(q==-61){ char fn[512]; if(scanf("%511s",fn)!=1) return 1; vector<array<int,2>> R; bool ok=dagInM(0,fn,R); RSM=-1; if(ok&&R.size()==1){ auto it=lastMap.find(R[0][1]); if(it!=lastMap.end()) RSM=it->second; } printf("R %d %zu\\n",RSM,boxes.size()); fflush(stdout); continue; }
    if(q==-62){ char fn[512]; if(scanf("%511s",fn)!=1) return 1; CKN=fn; continue; }
    if(q==-60){''')
rp("int b=-1; vt0=now(); if(S0){","int b=-1; vt0=now(); if(RSM>=0){ b=RSM; lastKeep=max<size_t>(500,prune(b,0)); } else if(S0){")
rp("for(int i:q_){ if(now()>=T0+sc){ q2.push_back(i); continue; }",'''for(size_t qi=0;qi<q_.size();qi++){ int i=q_[qi]; if(now()>=T0+sc){ q2.push_back(i); continue; } if(!CKN.empty()){ if(FILE*f=fopen((CKN+".ctl").c_str(),"r")){ char o[32]; double x; while(fscanf(f,"%31s %lf",o,&x)==2){ string s=o; if(s=="RACE") RACE=x; else if(s=="RG") RG=x; else if(s=="RQ") RQ=x; else if(s=="DN") DN=x; else if(s=="NOISE") noise=x; else if(s=="RMEM") RMEM=x; else if(s=="LT0") lim=x; } fclose(f); } if(now()-ckT>CKS){ vector<int> rs(q_.begin()+qi,q_.end()); rs.insert(rs.end(),q2.begin(),q2.end()); ckSave(good,rs); } }''')
rp("b=good; fprintf(stderr,\"## 남은 묶음\");","b=good; ckSave(good,q_); fprintf(stderr,\"## 남은 묶음\");")
open('lp/coreZ.cpp','w').write(s); print('ok22')
s=open('lp/coreZ.cpp').read()
# 19. 함께 풀기(SMP): 갈라진 프로그램들이 새로 얻은 증명 상자를 한 장부에 적고 서로 읽는다. 지는 쪽 수를 도는 차례를 저마다 다르게 해서 다른 곳을 풀게 한다
rp("int RACE=0;",r'''struct SmpL{ volatile u64 head; u64 pad[7]; }; SmpL*SMh=nullptr; u32*SMd=nullptr; const u64 SMcap=(2ull<<30)/4; u64 smCur=0,smTick=0,smOut=0,smIn=0,smBad=0; size_t smBase=0,SMX=12; int smMe=-1,SMP=0; vector<u8> smExp; vector<unordered_map<int,int>> smMap; unordered_map<int,pair<int,int>> smOrg;
void smpOpen(){ char*m=(char*)mmap(0,SMcap*4+64,PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS|MAP_NORESERVE,-1,0); if(m==MAP_FAILED){ SMh=nullptr; return; } SMh=(SmpL*)m; SMd=(u32*)(m+64); }
void smpStart(int me){ smMe=SMh?me:-1; smCur=0; smBase=boxes.size(); smExp.clear(); smMap.assign(16,{}); smOrg.clear(); smOut=smIn=smBad=0; }
void smpStop(){ smMe=-1; if(SMh) munmap((void*)SMh,SMcap*4+64); SMh=nullptr; SMd=nullptr; smExp.clear(); smMap.clear(); smOrg.clear(); }
void smpExport(int b){ if(b<(int)smBase) return; smExp.resize(boxes.size()-smBase,0); vector<int> ids,st; auto P=[&](int x){ if(x>=(int)smBase&&!smExp[x-smBase]){ smExp[x-smBase]=1; st.push_back(x); } }; P(b); while(!st.empty()){ int x=st.back(); st.pop_back(); ids.push_back(x); for(auto&k:KD[x]) if(k.first>=0) P(k.second); } sort(ids.begin(),ids.end());
  for(int x:ids){ const Box&B=boxes[x]; u64 len=5+B.n+2*KD[x].size(); u64 o=__atomic_fetch_add((u64*)&SMh->head,len,__ATOMIC_ACQ_REL); if(o+len+1>SMcap) return; u32*q=SMd+o; q[1]=smMe|(u32)B.res<<4|(u32)BY[x]<<8; q[2]=x; q[3]=B.n; q[4]=KD[x].size(); u32*w=q+5; for(int i=0;i<B.n;i++) *w++=pk(pool[B.off+i]); for(auto&k:KD[x]){ *w++=(u32)k.first; if(k.first<0) *w++=(u32)k.second; else if(k.second<(int)smBase) *w++=15u<<28|(u32)k.second; else { auto it=smOrg.find(k.second); if(it!=smOrg.end()) *w++=(u32)it->second.first<<28|(u32)it->second.second; else *w++=(u32)smMe<<28|(u32)k.second; } } __atomic_store_n(q,(u32)len,__ATOMIC_RELEASE); smOut++; } }
void smpImport(){ while(smCur+8<SMcap){ u32*q=SMd+smCur; u32 len=__atomic_load_n(q,__ATOMIC_ACQUIRE); if(!len) return; int ow=q[1]&15; if(ow!=smMe){ int res=q[1]>>4&1,y=q[1]>>8&0xffff,x=q[2],n=q[3],nk=q[4]; u32*w=q+5+n; vector<pair<int,int>> kd(nk); bool ok=true; for(auto&k:kd){ k.first=(int)w[0]; u32 v=w[1]; w+=2; if(k.first<0){ k.second=(int)v; continue; } int o=v>>28,id=v&((1u<<28)-1); if(o==15||o==smMe) k.second=id; else { auto it=smMap[o].find(id); if(it==smMap[o].end()){ ok=false; break; } k.second=it->second; } if(boxes[k.second].dead){ ok=false; break; } }
      if(ok){ Box B; B.off=pool.size(); B.n=n; B.res=res; B.dead=0; for(int i=0;i<n;i++){ u32 c=q[5+i]; pool.push_back({(u16)(c&0xffff),(u8)(c>>16&0xff),(u8)(c>>24)}); } int id=boxes.size(); boxes.push_back(B); LAY.resize(id,1); LAY.push_back(1); act.push_back(AINC*0.5f); pin.push_back(0); DS.push_back(255); KD.push_back(kd); BY.push_back(y); wlpush(LBS[1][res][y],n?pk(pool[B.off]):0xff000000u,id); smMap[ow][x]=id; smOrg[id]={ow,x}; smExp.resize(id-smBase+1,0); smExp[id-smBase]=1; smIn++; } else smBad++; }
    smCur+=len; } }
int RACE=0;''')
rp("int verify(int y){ int nn=NN;",r'''int verifyX(int y); int verify(int y){ if(smMe<0) return verifyX(y); if((++smTick&15)==0){ Mode m(1); smpImport(); } size_t b0=boxes.size(); int r=verifyX(y); if(r>=(int)smBase&&boxes.size()-b0>=SMX) smpExport(r); return r; }
int verifyX(int y){ int nn=NN;''')
rp("od.push_back({c>=0?0:isN[g]?1:2,g}); } stable_sort(od.begin(),od.end(),[](auto&a,auto&b){return a.first<b.first;});","od.push_back({c>=0?0:isN[g]?1:2,g}); } if(smMe>0){ for(size_t i=od.size();i>1;i--){ rseed=sm64(rseed); swap(od[i-1],od[rseed%i]); } stable_sort(od.begin(),od.end(),[](auto&a,auto&b){return (a.first>0)<(b.first>0);}); } else stable_sort(od.begin(),od.end(),[](auto&a,auto&b){return a.first<b.first;});")
rp("} if(VRND){ for(size_t i=od.size();i>1;i--){ seed=sm64(seed); swap(od[i-1],od[seed%i]); }","} if(VRND||smMe>0){ for(size_t i=od.size();i>1;i--){ rseed=sm64(rseed); swap(od[i-1],od[rseed%i]); }")
rp("struct SmpL{","u64 rseed=12345; struct SmpL{")
rp("double t0=now(); raceN++; vector<pid_t> kid(K,0);","double t0=now(); raceN++; vector<pid_t> kid(K,0); if(SMP) smpOpen();")
rp("seed=s0+raceN*101+k*7919; int b=run(lim);","seed=s0+raceN*101+k*7919; rseed=sm64(seed+k); if(SMP) smpStart(k); int b=run(lim); raceOut=smOut; raceIn=smIn; raceBad=smBad; smMe=-1;")
rp("raceK=k; rwin[k]++; return b; }","raceK=k; rwin[k]++; if(SMP) smpStop(); return b; }")
rp("int raceK=-1;","int raceK=-1; u64 raceOut=0,raceIn=0,raceBad=0;")
rp("if(win<0) return -1; RC->win=win;","if(win<0){ if(SMP) smpStop(); return -1; } RC->win=win;")
rp('fprintf(stderr,"## 경주 %d (이긴 횟수 %d %d %d %d)\\n",raceK,','fprintf(stderr,"## 경주 %d 냄 %llu 받음 %llu 버림 %llu (이긴 횟수 %d %d %d %d)\\n",raceK,(unsigned long long)raceOut,(unsigned long long)raceIn,(unsigned long long)raceBad,')
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="SMP") SMP=x; else if(s=="SMX") SMX=x;')
rp('else if(s=="LT0") lim=x; }','else if(s=="LT0") lim=x; else if(s=="SMP") SMP=x; else if(s=="SMX") SMX=x; }')
open('lp/coreZ.cpp','w').write(s); print('ok23')
s=open('lp/coreZ.cpp').read()
# 20. 증명 층 상자 목록의 크기 한도를 따로 정한다(LV1). 너무 작으면 방금 증명한 상자를 버리고 다시 푼다
rp("size_t LIVE1=200000;","size_t LIVE1=200000,LV1=1200000;")
rp("LIVE1=max<size_t>(200000,3*n);","LIVE1=max<size_t>(LV1,3*n);")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="LV1") LIVE1=LV1=x;')
rp("vector<int> tried; auto was=","u64 q_t0=0; (void)q_t0; vector<int> tried; auto was=")
open('lp/coreZ.cpp','w').write(s); print('ok24')
s=open('lp/coreZ.cpp').read()
# 21. 직접 풀기의 성적표(자리 수별 성공·실패)와, 나눠 가진 상자는 목록에서 늦게 버리기
rp("u64 DN=0,ndir=0,ndirS=0; double tdir=0;","u64 DN=0,ndir=0,ndirS=0; double tdir=0; u64 dhS[8]={0},dhF[8]={0}; double dtS[8]={0},dtF[8]={0}; void dprintH(){ fprintf(stderr,\"## 직접\"); for(int i=0;i<8;i++) if(dhS[i]||dhF[i]) fprintf(stderr,\" [%d] 성공 %llu %.1f초 실패 %llu %.1f초;\",i,(unsigned long long)dhS[i],dtS[i],(unsigned long long)dhF[i],dtF[i]); fprintf(stderr,\"\\n\"); for(int i=0;i<8;i++) dhS[i]=dhF[i]=0,dtS[i]=dtF[i]=0; }")
rp("double t0=now(); ndir++; build(); u64 k=0;","double t0=now(); u64 n0_=nodes; ndir++; build(); u64 k=0;")
rp("if(b>=0) ndirS++; tdir+=now()-t0; return b; }","if(b>=0) ndirS++; { double t=now()-t0; u64 q=nodes-n0_; int i=0; while(q>=10&&i<7){ q/=10; i++; } if(b>=0) dhS[i]++,dtS[i]+=t; else dhF[i]++,dtF[i]+=t; } tdir+=now()-t0; return b; }")
rp("sort(ids.begin(),ids.end());\n  for(int x:ids){ const Box&B=boxes[x];","sort(ids.begin(),ids.end());\n  for(int x:ids){ act[x]=AINC*1e5f; const Box&B=boxes[x];")
rp("smMap[ow][x]=id; smOrg[id]={ow,x};","act[id]=AINC*1e5f; smMap[ow][x]=id; smOrg[id]={ow,x};")
rp('fprintf(stderr,"## 경주 %d 냄','dprintH(); fprintf(stderr,"## 경주 %d 냄')
rp("if(!VQ) vprint();","if(!VQ&&now()-vlast>=10){ dprintH(); vprint(); }")
open('lp/coreZ.cpp','w').write(s); print('ok25')
s=open('lp/coreZ.cpp').read()
rp("static const int dn[8]={-1,10000,30000,100000,5000,30000,10000,60000};","static const int dn[8]={-1,2000,3000,10000,5000,2000,10000,20000};")
open('lp/coreZ.cpp','w').write(s); print('ok26')
s=open('lp/coreZ.cpp').read()
rp("u64 dhS[8]={0},dhF[8]={0};","vector<int> ALLB; u64 lvS[40]={0},lvF[40]={0}; int liveB(){ int c=0; for(int g:ALLB) if(fr[g]) c++; return min(c,39); } u64 dhS[8]={0},dhF[8]={0};")
s=s.replace("vector<int> ALLB;","@@",1).replace("vector<int> ALLB;","").replace("@@","vector<int> ALLB;") if s.count("vector<int> ALLB;")>1 else s
rp("double t=now()-t0; u64 q=nodes-n0_;","double t=now()-t0; (b>=0?lvS:lvF)[liveB()]++; u64 q=nodes-n0_;")
rp('fprintf(stderr,"\\n"); for(int i=0;i<8;i++) dhS[i]','fprintf(stderr," | 산묶음별 성공/실패"); for(int i=0;i<40;i++) if(lvS[i]||lvF[i]) fprintf(stderr," %d:%llu/%llu",i,(unsigned long long)lvS[i],(unsigned long long)lvF[i]); fprintf(stderr,"\\n"); for(int i=0;i<8;i++) dhS[i]')
open('lp/coreZ.cpp','w').write(s); print('ok27')
s=open('lp/coreZ.cpp').read()
# 22. 이어 할 때도 처음 막았던 묶음 전체(차례대로)를 계단 속 계단에 쓴다
rp("isN.assign(E,0); ALLB.clear(); for(auto&v:sg) for(int g:v) ALLB.push_back(g);","isN.assign(E,0); ALLB=ALLX; for(auto&v:sg) for(int g:v) if(std::find(ALLB.begin(),ALLB.end(),g)==ALLB.end()) ALLB.push_back(g);")
rp("vector<int> ALLB; vector<vector<int>> NWS;","vector<int> ALLB,ALLX; vector<vector<int>> NWS;")
rp("if(q==-62){","if(q==-63){ int n=rd(); ALLX.clear(); while(n--) ALLX.push_back(rd()); continue; }\n    if(q==-62){")
open('lp/coreZ.cpp','w').write(s); print('ok28')
s=open('lp/coreZ.cpp').read()
# 23. 계단 속 계단이 끝나 새 상자를 추릴 때 목록 색인을 끝부분만 고친다(전에는 통째로 다시 만들어 시간의 대부분을 썼다). 받은 상자는 버리지 않는다
rp("if(l.id.empty()||l.id.back()<id0) continue; size_t j=0; for(size_t i=0;i<l.id.size();i++) if(l.id[i]<id0||keep.count(l.id[i])){ l.id[j]=l.id[i]; l.w[j]=l.w[i]; j++; } if(j<l.id.size()){ l.id.resize(j); l.w.resize(j); l.built=0; l.vb.clear(); if(j>=96) wlbuild(l); } }",
"if(l.id.empty()||l.id.back()<id0) continue; size_t N=l.id.size(),p=lower_bound(l.id.begin(),l.id.end(),(u32)id0)-l.id.begin(); while(p<N&&(keep.count(l.id[p])||smOrg.count(l.id[p]))) p++; if(p==N) continue; if(l.built){ size_t b0=p>>9; for(size_t b=b0;(b+1)*l.K*16<=l.vb.size();b++) for(int k=0;k<l.K*2;k++) for(int w=0;w<8;w++){ size_t s0=b*512+w*64; u64&x=l.vb[b*l.K*16+k*8+w]; if(s0>=p) x=0; else if(s0+64>p) x&=(1ull<<(p-s0))-1; } } size_t j=p; vector<pair<u32,u32>> kp; for(size_t i=p;i<N;i++) if(keep.count(l.id[i])||smOrg.count(l.id[i])) kp.push_back({l.w[i],l.id[i]}); l.id.resize(j); l.w.resize(j); for(auto&q:kp){ l.w.push_back(q.first); l.id.push_back(q.second); if(l.built) wlbits(l,l.w.size()-1); } }")
open('lp/coreZ.cpp','w').write(s); print('ok29')
s=open('lp/coreZ.cpp').read()
rp("vector<unordered_map<int,int>> smMap; unordered_map<int,pair<int,int>> smOrg;","vector<unordered_map<int,int>> smMap;")
rp("size_t pruneFrom(int root,size_t id0){","unordered_map<int,pair<int,int>> smOrg;\nsize_t pruneFrom(int root,size_t id0){")
open('lp/coreZ.cpp','w').write(s); print('ok30')
s=open('lp/coreZ.cpp').read()
rp("if(PRN) pruneFrom(b,id0); }","if(PRN&&boxes.size()-id0>=PMIN) pruneFrom(b,id0); }")
rp("int nest(int y){","size_t PMIN=3000; int nest(int y){")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="PMIN") PMIN=x;')
open('lp/coreZ.cpp','w').write(s); print('ok31')
s=open('lp/coreZ.cpp').read()
# 24. 같은 점수의 상자가 한꺼번에 버려지던 것을 고친다. 깊은 계단 안의 상자는 나누지 않는다
rp("act[x]=AINC*1e5f; const Box&B=boxes[x];","act[x]=max(act[x],AINC*(50.f+x*1e-6f)); const Box&B=boxes[x];")
rp("act[id]=AINC*1e5f; smMap[ow][x]=id;","act[id]=AINC*(50.f+id*1e-6f); smMap[ow][x]=id;")
rp("if(r>=(int)smBase&&boxes.size()-b0>=SMX) smpExport(r);","if(nestd<=SMN&&r>=(int)smBase&&boxes.size()-b0>=SMX) smpExport(r);")
rp("SMX=12;","SMX=30; int SMN=1;")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="SMN") SMN=x;')
rp("if(keep[i]) act[i]=AINC*1e6f;","if(keep[i]) act[i]=AINC*(1e6f+i);")
open('lp/coreZ.cpp','w').write(s); print('ok32')
s=open('lp/coreZ.cpp').read()
# 25. 작은 계단의 맨 아래(모두 막은 판)는 직접 풀기 한도를 크게 준다
rp("if(DN&&hb<0){ int b=direct1(y,DN);","if(DN&&hb<0){ int b=direct1(y,nn?max(DN,NDN):DN);")
rp("size_t PMIN=3000;","size_t PMIN=3000;"); rp("u64 DN=0,ndir=0","u64 NDN=300000,DN=0,ndir=0")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="NDN") NDN=x;')
open('lp/coreZ.cpp','w').write(s); print('ok33')
s=open('lp/coreZ.cpp').read()
# 26. 길잡이 수가 반박되면: 반박이 이미 증명된 수를 모두 막고 작은 계단을 다시 놓는다(막은 수는 맨 나중에 되살린다). 짐작 층 계획은 그래도 안 될 때만 쓴다
rp("vector<pair<int,int>> L; for(int g:ALLB) if(fr[g]) L.push_back({g,fr[g]}); if(L.empty()) return -1;","vector<pair<int,int>> L,Lb; vector<int> bn; if(BAN) for(int g:outE[y]) if(fr[g]&&to[g]!=y){ dec(g); int c=vprobe(1,to[g]); inc(g); if(c>=0) bn.push_back(g); } for(int g:ALLB) if(fr[g]&&std::find(bn.begin(),bn.end(),g)==bn.end()) L.push_back({g,fr[g]}); for(int g:bn) L.push_back({g,fr[g]}); if(L.empty()) return -1;")
rp("size_t PMIN=3000; int nest","size_t PMIN=3000; int nest"); rp("u64 NDN=300000,","int BAN=1; u64 nban=0,nbanS=0; extern u64 nnest,nestok; u64 NDN=300000,")
rp("tried.push_back(g); if(c>=0) vs.flL++; build(); closure(y); }","tried.push_back(g); if(c>=0) vs.flL++; if(BAN&&NST&&c>=0){ nban++; int b=direct1(y,DN); if(b<0&&!(now()>vend||quitF)) b=nest(y); if(b>=0){ nbanS++; return b; } if(now()>vend||quitF) return -1; } build(); closure(y); }")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="BAN") BAN=x;')
rp('fprintf(stderr," | 산묶음별 성공/실패");','fprintf(stderr," | 다시놓기 %llu/%llu 계단 %llu/%llu | 산묶음별 성공/실패",(unsigned long long)nbanS,(unsigned long long)nban,(unsigned long long)nestok,(unsigned long long)nnest);')
open('lp/coreZ.cpp','w').write(s); print('ok34')
s=open('lp/coreZ.cpp').read()
rp("{ int p=plan(y,PLN); for(u64 m=PLN*8;p<0&&m<=PLX&&now()<vend;m*=8) p=plan(y,m);","{ double tp0=now(); int p=plan(y,PLN); for(u64 m=PLN*8;p<0&&m<=PLX&&now()<vend;m*=8) p=plan(y,m); if((LOGF&16)&&now()-tp0>0.3) fprintf(stderr,\"계획느림 %d 층 %d 바닥 %d 길잡이 %d 해본수 %zu 산묶음 %d %.1f초 답 %d 깊이 %zu\\n\",y,nestd,nn,hb,tried.size(),liveB(),now()-tp0,p<0?-1:boxes[p].res,vstk.size());")
open('lp/coreZ.cpp','w').write(s); print('ok35')
s=open('lp/coreZ.cpp').read()
# 27. 닫힘으로 얻은 W 길잡이는 수가 적혀 있지 않다: 새 단어를 막은 채로 지는 자식을 찾아 그 수를 길잡이로 쓴다
rp("int verifyX(int y){ int nn=NN;",'''u64 nhm=0,nhmS=0; int hintMove(int y,const vector<int>&mv){ if(NEWG.empty()) return -1; nhm++; vector<pair<int,int>> z; for(int g:NEWG){ int c=0; while(fr[g]){ dec(g); c++; } if(c) z.push_back({g,c}); } int r=-1; for(int ph=0;ph<2&&r<0;ph++) for(int g:mv) if(fr[g]){ dec(g); int c=ph?direct1(to[g],300):vprobe(0,to[g]); inc(g); if(c>=0&&boxes[c].res==0){ r=g; break; } } for(size_t i=z.size();i-->0;) for(int c=z[i].second;c>0;c--) inc(z[i].first); if(r>=0) nhmS++; return r; }
int verifyX(int y){ int nn=NN;''')
rp("nhint++; int hr=boxes[hb].res; if(hr==1&&!KD[hb].empty()&&KD[hb][0].first>=0&&fr[KD[hb][0].first]&&!in(Wm,to[KD[hb][0].first])){ int g=KD[hb][0].first;","nhint++; int hr=boxes[hb].res; int hg=-1; if(hr==1&&!KD[hb].empty()&&KD[hb][0].first>=0&&fr[KD[hb][0].first]&&!in(Wm,to[KD[hb][0].first])) hg=KD[hb][0].first; else if(hr==1){ hg=hintMove(y,mv); build(); closure(y); } if(hr==1&&hg>=0){ int g=hg;")
rp("if(DN&&hb<0){ int b=direct1(y,nn?max(DN,NDN):DN);","if(DN&&(hb<0||tried.empty())){ int b=direct1(y,nn?max(DN,NDN):DN);")
rp('fprintf(stderr," | 다시놓기 %llu/%llu','fprintf(stderr," | 수찾기 %llu/%llu 다시놓기 %llu/%llu')
rp('산묶음별 성공/실패",(unsigned long long)nbanS','산묶음별 성공/실패",(unsigned long long)nhmS,(unsigned long long)nhm,(unsigned long long)nbanS')
rp("int BAN=1; u64 nban=0,nbanS=0;","int BAN=1; u64 nban=0,nbanS=0; extern u64 nhm,nhmS;")
open('lp/coreZ.cpp','w').write(s); print('ok36')
s=open('lp/coreZ.cpp').read()
# 28. 막는 수에 닫힘으로 진 것이 보이는 수도 넣고, 막는 수가 늘어날 때만 같은 자리에서 계단을 다시 놓는다(끝없이 도는 것을 막는다)
rp("if(BAN) for(int g:outE[y]) if(fr[g]&&to[g]!=y){ dec(g); int c=vprobe(1,to[g]); inc(g); if(c>=0) bn.push_back(g); }","if(BAN){ build(); closure(y); for(int g:outE[y]) if(fr[g]&&to[g]!=y){ if(in(Wm,to[g])){ bn.push_back(g); continue; } dec(g); int c=vprobe(1,to[g]); inc(g); if(c>=0) bn.push_back(g); } } u64 k_=stKey(y); int old_=-1; { auto it=nkey.find(k_); if(it!=nkey.end()) old_=it->second; } if((int)bn.size()<=old_||nestd>200) return -1; if(nn_&&bn.empty()) return -1; struct R_{ u64 k; int o; ~R_(){ if(o<0) nkey.erase(k); else nkey[k]=o; } } r__{k_,old_}; nkey[k_]=bn.size();")
rp("size_t PMIN=3000; int nest(int y){","size_t PMIN=3000; unordered_map<u64,int> nkey; int nest(int y,bool nn_=false){")
rp("if(NST&&!nn){ b=nest(y); if(b>=0) return b;","if(NST&&(!nn||BAN)){ b=nest(y,nn); if(b>=0) return b;")
rp("b=nest(y); if(b>=0){ nbanS++; return b; }","b=nest(y,true); if(b>=0){ nbanS++; return b; }")
open('lp/coreZ.cpp','w').write(s); print('ok37')
s=open('lp/coreZ.cpp').read()
# 29. 비용 한도(BUD): 길잡이가 없는 새 자리는 정한 시간 안에만 풀어 보고, 안 되면 위에서 다른 답을 찾는다. 한 바퀴가 안 되면 한도를 3배로 늘린다
rp("u64 nhm=0,nhmS=0; int hintMove(",'''extern double BUD,curB; extern unordered_map<u64,float> vfB; extern u64 nter,nterS,nalt,naltS; int territory(int y,u64 fk,int ban,bool nn){ double sv=vend,b=curB,t0=now(); vend=min(vend,t0+b); curB=max(0.02,b/BDV); nter++; if(ban>=0) nalt++; int r=direct1(y,nn?max(DN,NDN):DN); if(r<0&&now()<vend&&!quitF){ XG=ban; r=nest(y,nn); XG=-1; } curB=b; bool outer=now()>sv; vend=sv; if(r>=0){ nterS++; if(ban>=0) naltS++; } else if(!outer&&!quitF){ vfB[fk]=b; vs.fail++; } return r; }
u64 nhm=0,nhmS=0; int hintMove(''')
rp("int BAN=1; u64 nban=0,nbanS=0;","int BAN=1,XG=-1; double BUD=0,curB=0,BDV=4; unordered_map<u64,float> vfB; u64 nter=0,nterS=0,nalt=0,naltS=0; u64 nban=0,nbanS=0;")
s=s.replace("extern double BUD,curB; extern unordered_map<u64,float> vfB; extern u64 nter,nterS,nalt,naltS; ","",1)
rp("vector<int> bn; if(BAN){ build(); closure(y); for(int g:outE[y]) if(fr[g]&&to[g]!=y){ if(in(Wm,to[g])){ bn.push_back(g); continue; }","vector<int> bn; int xg=XG; XG=-1; if(BAN){ build(); closure(y); for(int g:outE[y]) if(fr[g]&&(to[g]!=y||g==xg)){ if(g==xg||in(Wm,to[g])){ bn.push_back(g); continue; }")
rp("if(it!=vfM.end()&&it->second>=VLV) return -1; }","if(it!=vfM.end()&&it->second>=VLV) return -1; if(BUD>0){ auto j=vfB.find(fk); if(j!=vfB.end()&&j->second>=curB*0.99f) return -1; } }")
rp("tried.push_back(g); if(c>=0) vs.flL++; if(BAN&&NST&&c>=0){","tried.push_back(g); if(c>=0) vs.flL++; if(BUD>0) return territory(y,fk,c<0?g:-1,true); if(BAN&&NST&&c>=0){")
rp("if(now()>vend||quitF) return -1; if(HINT==2){","if(now()>vend||quitF) return -1; if(BUD>0){ vfB[fk]=curB; vs.fail++; return -1; } if(HINT==2){")
rp("if(DN&&(hb<0||tried.empty())){","if(BUD>0) return territory(y,fk,-1,nn);\n  if(DN&&(hb<0||tried.empty())){")
rp("for(VLV=1;b<0&&now()<vend&&!quitF&&VLV<4;VLV++,PLN*=3){ vstk.clear(); vfM.clear();","for(VLV=1;b<0&&now()<vend&&!quitF&&VLV<(BUD>0?14:4);VLV++,PLN*=3){ if(BUD>0){ curB=BUD*pow(3.0,VLV-1); if(VLV==1) vfB.clear(); if(VLV>1) fprintf(stderr,\"## 한도 %.1f초 (%.0f초)\\n\",curB,now()-vt0); } vstk.clear(); vfM.clear();")
rp("return b=VLV==1?","return b=VLV==1?",0) if False else None
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="BUD") BUD=x; else if(s=="BDV") BDV=x;')
rp('fprintf(stderr," | 수찾기 %llu/%llu','fprintf(stderr," | 새자리 %llu/%llu 다른답 %llu/%llu | 수찾기 %llu/%llu')
rp('산묶음별 성공/실패",(unsigned long long)nhmS','산묶음별 성공/실패",(unsigned long long)nterS,(unsigned long long)nter,(unsigned long long)naltS,(unsigned long long)nalt,(unsigned long long)nhmS')
open('lp/coreZ.cpp','w').write(s); print('ok38')
s=open('lp/coreZ.cpp').read()
rp("else if(!outer&&!quitF){ vfB[fk]=b; vs.fail++; } return r; }",'''else if(!outer&&!quitF){ vfB[fk]=b; vs.fail++; } if((LOGF&32)&&nestd<=1&&now()-t0>2.5){ fprintf(stderr,"못품새자리 %d 층 %d 금지 %d 한도 %.1f 걸림 %.1f 답 %s 산묶음 %d :",y,nestd,ban,b,now()-t0,r<0?(outer?"밖":"?"):boxes[r].res?"W":"L",liveB()); for(auto&a:vstk) fprintf(stderr," %d",a[0]); fprintf(stderr,"\\n"); } return r; }''')
open('lp/coreZ.cpp','w').write(s); print('ok39')
s=open('lp/coreZ.cpp').read()
# 30. 장부를 아주 길게 잡고, 모두가 읽은 앞부분은 메모리에서 지운다
rp("struct SmpL{ volatile u64 head; u64 pad[7]; };","struct SmpL{ volatile u64 head; volatile u64 cur[16]; volatile u64 freed; volatile int nk; u64 pad[494]; };")
rp("const u64 SMcap=(2ull<<30)/4;","const u64 SMcap=(48ull<<30)/4;")
s=s.replace("SMcap*4+64","SMcap*4+4096"); rp("SMd=(u32*)(m+64);","SMd=(u32*)(m+4096);")
rp("void smpImport(){ while(","void smpFree(){ SMh->cur[smMe]=smCur; int nk=SMh->nk; if(!nk) return; u64 m=~0ull; for(int k=0;k<nk;k++) { u64 c_=SMh->cur[k]; if(c_<m) m=c_; } u64 a=SMh->freed,b=(m*4)&~((1ull<<20)-1); if(b>a+(16ull<<20)&&__sync_bool_compare_and_swap((u64*)&SMh->freed,a,b)) madvise((char*)SMd+a,b-a,MADV_REMOVE); }\nvoid smpImport(){ if((smTick&1023)==0) smpFree(); while(")
rp("if(SMP) smpOpen();","if(SMP){ smpOpen(); if(SMh) SMh->nk=K; }")
rp("if(pool.own()>max<size_t>(hardMin,lastHard*2)) hardGC(); }","if(pool.own()>max<size_t>(hardMin,lastHard*HGR)) hardGC(); }",2)
rp("vector<WL> HLB[2]; vector<int> HOLD;","double HGR=1.5; vector<WL> HLB[2]; vector<int> HOLD;")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="HGR") HGR=x;')
rp("if((LOGF&32)&&nestd<=1&&now()-t0>2.5)","if((LOGF&32)&&nestd<=0&&now()-t0>1)")
open('lp/coreZ.cpp','w').write(s); print('ok40')
s=open('lp/coreZ.cpp').read()
# 31. 가까운 상자 길잡이(NEAR): 새 자리에서 조건 몇 개만 어긋난 상자를 찾아, 어긋난 묶음만 바꿔 놓은 판을 길잡이 판으로 삼고 따라 내려간다. 만드는 상자는 모두 보통 규칙으로 만든 참인 상자다
rp("void setN(const vector<int>&v){ for(int g:NEWG) isN[g]=0; NEWG=v; for(int g:NEWG) isN[g]=1; }",'''vector<int> NOF; vector<vector<int>> NWO; void setN(const vector<int>&v,const vector<int>&o=vector<int>()){ for(int g:NEWG) isN[g]=0; NEWG=v; NOF=o; for(size_t i=0;i<NEWG.size();i++) isN[NEWG[i]]=i<NOF.size()&&NOF[i]>0?0:1; }
void hintOn(vector<pair<int,int>>&z){ for(size_t i=0;i<NEWG.size();i++){ int g=NEWG[i],o=i<NOF.size()?NOF[i]:0,c=0; if(o>0){ while(o-->0&&fr[g]<cap_[g]){ inc(g); c--; } } else { int m=o?-o:999; while(m-->0&&fr[g]){ dec(g); c++; } } if(c) z.push_back({g,c}); } }
void hintOff(vector<pair<int,int>>&z){ for(size_t i=z.size();i-->0;){ int g=z[i].first,c=z[i].second; for(;c>0;c--) inc(g); for(;c<0;c++) dec(g); } }''')
rp("vector<pair<int,int>> z; for(int g:NEWG){ int c=0; while(fr[g]){ dec(g); c++; } if(c) z.push_back({g,c}); } int b=-1;","vector<pair<int,int>> z; hintOn(z); int b=-1;")
rp("if(b<0) b=vprobe(1,y); } for(size_t i=z.size();i-->0;) for(int c=z[i].second;c>0;c--) inc(z[i].first); return b; }","if(b<0) b=vprobe(1,y); } hintOff(z); return b; }")
rp("vector<pair<int,int>> z; for(int g:NEWG){ int c=0; while(fr[g]){ dec(g); c++; } if(c) z.push_back({g,c}); } int r=-1;","vector<pair<int,int>> z; hintOn(z); int r=-1;")
rp("for(size_t i=z.size();i-->0;) for(int c=z[i].second;c>0;c--) inc(z[i].first); if(r>=0) nhmS++;","hintOff(z); if(r>=0) nhmS++;")
rp("NWS.push_back(NEWG); for(auto&p:L)","NWS.push_back(NEWG); NWO.push_back(NOF); for(auto&p:L)")
rp("setN(NWS.back()); NWS.pop_back();","setN(NWS.back(),NWO.back()); NWS.pop_back(); NWO.pop_back();")
rp("int territory(int y,u64 fk,int ban,bool nn){",'''int NEAR=0; double NRV=3,NRA=1,NRT=5; u64 nnr=0,nnrS=0,nnr0=0; double tnr=0,tnrF=0; int nrd=0; unordered_set<u64> nrB; u64 nrH[10]={0},nrS[10]={0}; double nrT[10]={0};
int nearTry(int y,u64 fk){ if(nrB.count(fk)||nrd>150) return -1; int best=-1; double bs=NRV+0.01; for(int r=1;r>=0;r--) for(u32 id:LBS[1][r][y].id){ const Box&B=boxes[id]; if(B.dead) continue; double v=0; for(int i=0;i<B.n&&v<bs;i++){ const C&c=pool[B.off+i]; if(fr[c.g]<c.lb) v+=NRA; else if(c.ub!=UI&&fr[c.g]>c.ub) v+=1; } if(v>=bs) continue; if(r==1&&!KD[id].empty()&&KD[id][0].first>=0&&!fr[KD[id][0].first]){ v+=1; if(v>=bs) continue; } bs=v; best=id; } if(best<0){ nnr0++; return -1; }
  vector<int> gs,os; { const Box&B=boxes[best]; for(int i=0;i<B.n;i++){ const C&c=pool[B.off+i]; if(fr[c.g]<c.lb){ gs.push_back(c.g); os.push_back((int)c.lb-fr[c.g]); } else if(c.ub!=UI&&fr[c.g]>c.ub){ gs.push_back(c.g); os.push_back(c.ub?(int)c.ub-fr[c.g]:0); } } } int hr=boxes[best].res; double t0=now(),sv=vend; int hv=min(9,(int)gs.size()); nnr++; nrH[hv]++; nrd++; nrB.insert(fk); int b=-1; { Hold hold_; HOLD.push_back(best); size_t id0=boxes.size(); NWS.push_back(NEWG); NWO.push_back(NOF); setN(gs,os); vend=min(vend,t0+NRT); b=verify(y); vend=sv; setN(NWS.back(),NWO.back()); NWS.pop_back(); NWO.pop_back(); if(b>=0&&PRN&&boxes.size()-id0>=PMIN) pruneFrom(b,id0); } nrB.erase(fk); nrd--; double e=now()-t0; nrT[hv]+=e; if(b>=0){ nnrS++; nrS[hv]++; } else tnrF+=e; if((LOGF&64)&&nrd==0&&e>0.3) fprintf(stderr,"가까움 %d 짐작 %s 어긋남 %d 답 %s %.1f초\\n",y,hr?"W":"L",(int)gs.size(),b<0?"?":boxes[b].res?"W":"L",e); return b; }
int territory(int y,u64 fk,int ban,bool nn){''')
rp("int r=direct1(y,nn?max(DN,NDN):DN); if(r<0&&now()<vend&&!quitF){ XG=ban;","int r=direct1(y,nn&&!NEAR?max(DN,NDN):DN); if(NEAR&&r<0&&now()<vend&&!quitF) r=nearTry(y,fk); if(NEAR&&nn&&r<0&&now()<vend&&!quitF) r=direct1(y,NDN); if(r<0&&now()<vend&&!quitF){ XG=ban;")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="NEAR") NEAR=x; else if(s=="NRV") NRV=x; else if(s=="NRA") NRA=x; else if(s=="NRT") NRT=x;')
rp("void dprintH(){","void nrPrint(); void dprintH(){ nrPrint();")
rp("int hintMove(int y,const vector<int>&mv){",'''int hintMove(int y,const vector<int>&mv); void nrPrint(){ if(!NEAR) return; fprintf(stderr,"## 가까움 %llu/%llu 없음 %llu 실패시간 %.1f :",(unsigned long long)nnrS,(unsigned long long)nnr,(unsigned long long)nnr0,tnrF); for(int i=0;i<10;i++) if(nrH[i]) fprintf(stderr," %d:%llu/%llu(%.1f초)",i,(unsigned long long)nrS[i],(unsigned long long)nrH[i],nrT[i]); fprintf(stderr,"\\n"); }
int hintMove(int y,const vector<int>&mv){''')
open('lp/coreZ.cpp','w').write(s); print('ok41')
s=open('lp/coreZ.cpp').read()
# 32. 펼치기(EXPN): 규칙으로만 이긴 자리처럼 길잡이 수가 없고 계단도 안에서 되돌이표일 때, 후보 수를 시간을 나눠 하나씩 실제로 풀어 본다
rp("int territory(int y,u64 fk,int ban,bool nn){",'''double EXPN=0,EXM=3; u64 nex=0,nexS=0; double tex=0; int exd=0; int expandY(int y,int ban){ nex++; double t0=now(); exd++; struct E_{ double t; ~E_(){ exd--; tex+=now()-t; } } e__{t0}; Hold hold_; vector<int> mv,r; build(); closure(y); for(int g:outE[y]) if(al[g]&&!in(Wm,to[g])) mv.push_back(g); if(mv.empty()) return -1; vector<pair<int,int>> z; vector<int> sc(mv.size(),2); if(!NEWG.empty()){ hintOn(z); for(size_t i=0;i<mv.size();i++) if(fr[mv[i]]){ dec(mv[i]); if(vprobe(0,to[mv[i]])>=0) sc[i]=0; else if(vprobe(1,to[mv[i]])>=0) sc[i]=3; inc(mv[i]); } hintOff(z); } for(size_t i=0;i<mv.size();i++) if(sc[i]==2&&to[mv[i]]==y) sc[i]=1; vector<int> o(mv.size()); iota(o.begin(),o.end(),0); if(smMe>0) for(size_t i=o.size();i>1;i--){ rseed=sm64(rseed); swap(o[i-1],o[rseed%i]); } stable_sort(o.begin(),o.end(),[&](int a,int b){ return sc[a]<sc[b]; }); vector<int> bx(mv.size(),-1); double lim=curB; 
  for(double b=EXPN;;b*=EXM){ int left=0; for(int i:o) if(bx[i]<0){ int g=mv[i]; if(g==ban&&b<lim/9) { left++; continue; } double sv=vend,sb=curB; vend=min(vend,now()+b); curB=min(curB,b); vstk.push_back({g,i,(int)mv.size()}); vmaxd=max(vmaxd,(int)vstk.size()); dec(g); int c=verify(to[g]); inc(g); vstk.pop_back(); vend=sv; curB=sb; if(c>=0){ HOLD.push_back(c); if(boxes[c].res==0){ nexS++; build(); closure(y); if((LOGF&64)&&now()-t0>1&&exd<=2) fprintf(stderr,"펼침 %d 이김 %d %.1f초 후보 %zu 층 %d\\n",y,g,now()-t0,mv.size(),exd); return solvedW(y,g,c); } bx[i]=c; } else left++; if(now()>vend||quitF) return -1; } if(!left){ build(); closure(y); vector<Ch> cs; bool ok_=true; for(int g:outE[y]) if(al[g]&&!in(Wm,to[g])){ int k=std::find(mv.begin(),mv.end(),g)-mv.begin(); if(k>=(int)mv.size()){ ok_=false; break; } Ch x{}; x.g=g; x.box=bx[k]; cs.push_back(x); } if(!ok_) return -1; nexS++; if((LOGF&64)&&now()-t0>1&&exd<=2) fprintf(stderr,"펼침 %d 짐 %.1f초 후보 %zu 층 %d\\n",y,now()-t0,mv.size(),exd); return solvedL(y,cs); } if(b>=lim) return -1; } }
int territory(int y,u64 fk,int ban,bool nn){''')
rp("r=nest(y,nn); XG=-1; } curB=b;","r=nest(y,nn); XG=-1; } if(EXPN>0&&r<0&&now()<vend&&!quitF){ curB=b; r=expandY(y,ban); } curB=b;")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="EXPN") EXPN=x; else if(s=="EXM") EXM=x;')
rp('fprintf(stderr,"## 가까움 %llu/%llu 없음 %llu 실패시간 %.1f :",','fprintf(stderr,"## 펼침 %llu/%llu %.1f초\\n",(unsigned long long)nexS,(unsigned long long)nex,tex); fprintf(stderr,"## 가까움 %llu/%llu 없음 %llu 실패시간 %.1f :",')
open('lp/coreZ.cpp','w').write(s); print('ok42')
s=open('lp/coreZ.cpp').read()
# 33. 이기는 길잡이 수에 시간 한도(EXW)를 두고, 넘기면 펼치기로 넘어간다. 펼치기는 배운 승률(rate)이 낮은 글자로 보내는 수를 먼저, 좋은 후보에 시간을 더 준다
rp("int expandY(int y,int ban){","double EXW=0,EXH=4; int expandY(int y,int ban,int hg=-1){")
rp("if(sc[i]==2&&to[mv[i]]==y) sc[i]=1;","if(sc[i]==2&&to[mv[i]]==y) sc[i]=1; vector<float> rt(mv.size()); for(size_t i=0;i<mv.size();i++){ dec(mv[i]); rt[i]=rate(to[mv[i]]); inc(mv[i]); if(smMe>0){ rseed=sm64(rseed); rt[i]+=0.12f*smMe*((rseed%1000)/1000.f-0.5f); } if(mv[i]==hg) sc[i]=-1; }")
rp("if(smMe>0) for(size_t i=o.size();i>1;i--){ rseed=sm64(rseed); swap(o[i-1],o[rseed%i]); } stable_sort(o.begin(),o.end(),[&](int a,int b){ return sc[a]<sc[b]; });","stable_sort(o.begin(),o.end(),[&](int a,int b){ return sc[a]!=sc[b]?sc[a]<sc[b]:rt[a]<rt[b]; });")
rp("for(double b=EXPN;;b*=EXM){ int left=0; for(int i:o) if(bx[i]<0){ int g=mv[i];","for(double b0=EXPN;;b0*=EXM){ int left=0,rk=0; for(int i:o) if(bx[i]<0){ int g=mv[i]; double b=min(lim,b0*(g==hg?EXH:rk<3?1:rk<6?0.5:0.2)); rk++; if(b<0.15&&b<lim){ left++; continue; }")
rp("if(b>=lim) return -1; } }\nint territory(","if(b0*0.2>=lim) return -1; } }\nint territory(")
rp("int c=down(g,0,-1); if(c>=0&&boxes[c].res==0){ vs.made++; nhW++; return solvedW(y,g,c); }","double sv_=vend; if(EXPN>0&&EXW>0) vend=min(vend,now()+EXW); int c=down(g,0,-1); vend=sv_; if(c>=0&&boxes[c].res==0){ vs.made++; nhW++; return solvedW(y,g,c); } if(EXPN>0&&EXW>0&&c<0&&now()<vend&&!quitF){ int b=expandY(y,-1,g); return b; }")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="EXW") EXW=x; else if(s=="EXH") EXH=x;')
open('lp/coreZ.cpp','w').write(s); print('ok43')
s=open('lp/coreZ.cpp').read()
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="CKS") CKS=x;')
open('lp/coreZ.cpp','w').write(s); print('ok44')
s=open('lp/coreZ.cpp').read()
# 45. 실패한 단계의 상자 지키기(KF: 지킬 상자 수). 경주에서 아무도 못 풀면 어버이가 나눔판에서 상자를 받아 두고, 다음 단계들에서도 쓴다
rp("size_t prune(int root,size_t from){","size_t KF=0; vector<u8> xk; deque<int> xkq; void xkAdd(int a,int b){ xk.resize(max<size_t>(xk.size(),b),0); for(int i=a;i<b;i++) if(!xk[i]){ xk[i]=1; xkq.push_back(i); } while(xkq.size()>KF){ xk[xkq.front()]=0; xkq.pop_front(); } }\nsize_t prune(int root,size_t from){")
rp("if(keep[l.id[i]]||l.id[i]<from){","if(keep[l.id[i]]||l.id[i]<from||((size_t)l.id[i]<xk.size()&&xk[l.id[i]])){")
rp("if(SMh) SMh->nk=K; }\n","if(SMh) SMh->nk=K+(KF>0); }\n")
rp("double t1=-1; int win=-1; while(true){ usleep(20000);","size_t kb0=boxes.size(); if(KF&&SMP&&SMh) smpStart(K); double t1=-1; int win=-1; while(true){ usleep(20000); if(KF&&SMP&&SMh&&smCur!=~0ull){ if(boxes.size()-kb0<KF){ Mode m(1); smpImport(); smpFree(); } else { SMh->cur[K]=~0ull; smCur=~0ull; } }")
rp("if(win<0){ if(SMP) smpStop(); return -1; }","if(win<0){ if(KF&&SMP&&SMh&&smCur!=~0ull){ Mode m(1); smpImport(); } smMe=-1; if(SMP) smpStop(); if(KF){ xkAdd(kb0,boxes.size()); fprintf(stderr,\"## 실패에서 지킨 상자 %zu 모두 %zu\\n\",boxes.size()-kb0,xkq.size()); } return -1; }")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="KF") KF=x;')
open('lp/coreZ.cpp','w').write(s); print('ok45')
s=open('lp/coreZ.cpp').read()
# 46. -64 파일 수 상자번호.. : 여러 뿌리의 증명을 한 파일로 적는다(수리한 자리 모으기)
rp("    if(q==-61){","    if(q==-64){ char fn[512]; int k; if(scanf(\"%511s %d\",fn,&k)!=2) return 1; vector<array<int,2>> R; for(int i=0;i<k;i++){ int x=rd(); R.push_back({i,x}); } dagOutM(R,0,fn); printf(\"D %d\\n\",k); fflush(stdout); continue; }\n    if(q==-61){")
open('lp/coreZ.cpp','w').write(s); print('ok46')
s=open('lp/coreZ.cpp').read()
# 47. 빌린 상자 지키기(이어 하기에서 바로 지워지던 잘못) + 옛 증명 따라가기(REP): 옛 증명을 그대로 걸으며 깨진 자리만 새로 푼다
rp("vector<array<int,2>> R; bool ok=dagInM(0,fn,R); RSM=-1;","vector<array<int,2>> R; size_t bb0=boxes.size(); bool ok=dagInM(0,fn,R); RSM=-1; if(ok&&R.size()>1){ xk.resize(boxes.size(),0); for(size_t i=bb0;i<boxes.size();i++) xk[i]=1; }")
rp("int q; while(","double REP=0,REP1=0.3,REP2=3,REPV=2; int q; while(") if "int q; while(" in s else None
rp("auto rep=[&](int i,int b,size_t rest){","""struct Rp{ int x; vector<int> p; }; vector<Rp> rpS; vector<int> rpP; unordered_map<int,int> rpB; double rpEnd=0; u64 rpV=0,rpL=0,rpF=0; auto leaf=[&](int yy,double t){ int o=y; y=yy; int b=run(t); y=o; rpL++; return b; };
      function<int(int,int&)> replay=[&](int x,int&lv)->int{ int yy=BY[x]; lv=0; { Mode md(1); int b=vprobe(0,yy); if(b<0) b=vprobe(1,yy); if(b>=0) return b; } if(now()>rpEnd){ lv=99; return -1; } { auto it=rpB.find(x); if(it!=rpB.end()&&it->second>=REPV){ lv=2; return -1; } } rpV++; int r=boxes[x].res,wo=0; bool fl=false; vector<pair<int,int>> ks=KD[x]; for(auto&k:ks){ if(k.first<0||k.second<0||!fr[k.first]) continue; dec(k.first); rpP.push_back(k.first); int l2=0; int c=replay(k.second,l2); rpP.pop_back(); inc(k.first); if(c<0) wo=max(wo,l2); else if(r==0&&boxes[c].res==0){ fl=true; rpF++; break; } }
        if(!fl&&wo>=2){ lv=wo+1; return -1; } int b=leaf(yy,REP1); if(b<0&&(fl||!wo)) b=leaf(yy,REP2); if(b<0){ if(!wo) rpS.push_back({x,rpP}); rpB[x]++; lv=wo+1; return -1; } return b; };
      auto replayStage=[&](int root,double lim){ rpS.clear(); rpB.clear(); rpP.clear(); rpV=rpL=rpF=0; double t0=now(); rpEnd=t0+lim; size_t kb0=boxes.size(); int lv=0; int c=replay(root,lv); fprintf(stderr,"## 따라가기 %s 본 상자 %llu 푼 자리 %llu 뒤집힘 %llu 막힘 %zu %.1f초 새 상자 %zu\\n",c<0?"?":boxes[c].res?"W":"L",(unsigned long long)rpV,(unsigned long long)rpL,(unsigned long long)rpF,rpS.size(),now()-t0,boxes.size()-kb0); for(auto&z:rpS){ fprintf(stderr,"## 막힌 자리 %d %d :",BY[z.x],(int)boxes[z.x].res); for(int g:z.p) fprintf(stderr," %d",g); fprintf(stderr,"\\n"); } if(c<0&&KF) xkAdd(kb0,boxes.size()); return c; };
      auto rep=[&](int i,int b,size_t rest){""")
rp("int c=racerun(run,lim,cntf);","int c=-1; if(REP>0) c=replayStage(good,lim); if(c<0&&REP<2) c=racerun(run,lim,cntf);")
rp('else if(s=="SLC") SLC=x;','else if(s=="SLC") SLC=x; else if(s=="REP") REP=x; else if(s=="REP1") REP1=x; else if(s=="REP2") REP2=x; else if(s=="REPV") REPV=x;')
open('lp/coreZ.cpp','w').write(s); print('ok47')
s=open('lp/coreZ.cpp').read()
# 48. 규칙 한 번으로 끝낸 상자 펼치기(REPX): 새 단어를 숨긴 옛 판의 답을 길잡이로 한 수씩 펼친다
rp("double REP=0,REP1=0.3,","double REPM=20,REP3=12,REPX=1,REPO=0.3,REPC=20000; double REP=0,REP1=0.3,")
rp("function<int(int,int&)> replay=","""u64 rpCap=~0ull,rpX=0,rpN=0; function<int(int,int&)> replay; auto old=[&](int z,double t){ vector<pair<int,int>> hd; for(int g:NEWG){ int c=0; while(fr[g]){ dec(g); c++; } if(c) hd.push_back({g,c}); } int b=leaf(z,t); for(size_t i=hd.size();i-->0;) for(int c=0;c<hd[i].second;c++) inc(hd[i].first); return b; };
      auto vp=[&](int z){ Mode md(1); int b=vprobe(0,z); if(b<0) b=vprobe(1,z); return b; };
      auto expand=[&](int yy,int r,int&lv)->int{ rpX++; vector<array<int,3>> cd; vector<int> mv; for(int h:outE[yy]) if(fr[h]) mv.push_back(h);
        if(r==0){ vector<array<int,2>> td; for(int h:mv){ dec(h); int z=to[h]; int b=vp(z); if(b<0) b=leaf(z,0.01); int ob=b<0?old(z,REPO):-1; if(b<0&&ob<0) b=leaf(z,REP3); inc(h); if(b>=0){ if(boxes[b].res==0){ lv=0; return leaf(yy,REP2); } continue; } if(ob<0||boxes[ob].res==0){ rpP.push_back(h); rpS.push_back({ob<0?-1-z:ob,rpP}); rpP.pop_back(); lv=2; return -1; } td.push_back({h,ob}); }
          for(auto&q:td){ dec(q[0]); rpP.push_back(q[0]); int l2=0; int c=replay(q[1],l2); rpP.pop_back(); inc(q[0]); if(c<0){ lv=max(l2,1)+1; return -1; } if(boxes[c].res==0) break; } lv=0; int b=leaf(yy,REP2); if(b<0) lv=2; return b; }
        for(int h:mv){ dec(h); int z=to[h]; int b=vp(z); if(b<0) b=leaf(z,0.01); int ob=b<0?old(z,REPO):-1; inc(h); if(b>=0&&boxes[b].res==0){ lv=0; return leaf(yy,REP2); } if(ob>=0&&boxes[ob].res==0) cd.push_back({boxes[ob].n,h,ob}); } for(double tt=REPO*4;cd.empty()&&tt<REPM&&now()<rpEnd;tt*=4) for(int h:mv){ dec(h); int z=to[h]; int ob=old(z,tt); inc(h); if(ob>=0&&boxes[ob].res==0){ rpN++; cd.push_back({boxes[ob].n,h,ob}); break; } } sort(cd.begin(),cd.end());
        u64 c0=rpCap; for(double B=30;B<REPC*3&&!cd.empty();B*=6){ if(rpV>=c0||now()>rpEnd) break; for(auto&q:cd){ rpCap=min(c0,rpV+(u64)B); size_t s0=rpS.size(); dec(q[1]); rpP.push_back(q[1]); int l2=0; int c=replay(q[2],l2); rpP.pop_back(); inc(q[1]); bool cap=rpV>=rpCap; rpCap=c0; if(c>=0&&boxes[c].res==0){ rpS.resize(s0); lv=0; return leaf(yy,REP2); } rpS.resize(s0); if(!cap) q[0]=-1; if(rpV>=c0||now()>rpEnd) break; } cd.erase(remove_if(cd.begin(),cd.end(),[](const array<int,3>&q){ return q[0]==-1; }),cd.end()); } lv=rpV>=rpCap||now()>rpEnd?99:2; return -1; };
      replay=""")
rp("if(now()>rpEnd){ lv=99; return -1; }","if(now()>rpEnd||rpV>=rpCap){ lv=99; return -1; }")
rp("if(!fl&&wo>=2){ lv=wo+1; return -1; } int b=leaf(yy,REP1); if(b<0&&(fl||!wo)) b=leaf(yy,REP2);","if(!fl&&wo>=2){ lv=wo+1; return -1; } int b=leaf(yy,REP1); if(b<0&&REPX>0&&!fl&&!wo){ int l2=0; b=expand(yy,r,l2); if(b<0&&l2>=99){ lv=99; return -1; } } if(b<0&&REPX<=0&&(fl||!wo)) b=leaf(yy,REP2);")
rp("rpV=rpL=rpF=0;","rpV=rpL=rpF=rpX=rpN=0; rpCap=~0ull;")
rp('새 상자 %zu\\n",','새 상자 %zu 펼침 %llu 규칙수 %llu\\n",'); rp("boxes.size()-kb0); for(auto&z:rpS){","boxes.size()-kb0,(unsigned long long)rpX,(unsigned long long)rpN); for(auto&z:rpS){ if(z.x<0){ fprintf(stderr,\"## 막힌 자리 %d 9 :\",-1-z.x); for(int g:z.p) fprintf(stderr,\" %d\",g); fprintf(stderr,\"\\n\"); continue; }")
rp('else if(s=="REPV") REPV=x;','else if(s=="REPV") REPV=x; else if(s=="REPX") REPX=x; else if(s=="REP3") REP3=x; else if(s=="REPM") REPM=x; else if(s=="REPO") REPO=x; else if(s=="REPC") REPC=x;')
open('lp/coreZ.cpp','w').write(s); print('ok48')
