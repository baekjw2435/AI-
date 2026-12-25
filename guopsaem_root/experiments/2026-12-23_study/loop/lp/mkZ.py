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
rp("vector<int> NEWG; vector<u8> isN;","vector<int> ALLB; vector<vector<int>> NWS; int NST=0,NN=0; u64 nnest=0,nestok=0; int nestm=0; vector<int> NEWG; vector<u8> isN; int verify(int y);")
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
