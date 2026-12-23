"""core.cpp -> lp/coreR.cpp : 역할(차례)을 구별하는 판. 단어 묶음은 (2i: A가 내는 것, 2i+1: B가 내는 것) 짝으로 들어오고 남은 수를 함께 쓴다. 글자 자리 512개까지."""
import re
s=open('core.cpp').read()
def R(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:70],c); s=s.replace(a,b)
R("inline void dec(int g){ if(fr[g]==cap_[g]){uat[g]=usedL.size();usedL.push_back(g);} fr[g]--; } inline void inc(int g){ fr[g]++; if(","inline void dec(int g){ g&=~1; if(fr[g]==cap_[g]){uat[g]=usedL.size();usedL.push_back(g);} fr[g]--; fr[g^1]--; } inline void inc(int g){ g&=~1; fr[g]++; fr[g^1]++; if(")
R("inline float ic(int g,int lb,int ub){ int cap","inline float ic(int g,int lb,int ub){ g&=~1; int cap")
R("void add(u32 g,int lb,int ub){ if","void add(u32 g,int lb,int ub){ g&=~1u; if")
R("if((int)c.g==g){ add(g,c.lb","if((int)c.g==(g&~1)){ add(g,c.lb")
R("if((int)c.g==g){ l=l?l+1:0;","if((int)c.g==(g<0?g:g&~1)){ l=l?l+1:0;")
R("if((int)pool[boxes[b].off+i].g==g) bad=true;","if((int)pool[boxes[b].off+i].g==(g&~1)) bad=true;")
R("if((int)pool[b.off+j].g==g){bad=true;break;}","if((int)pool[b.off+j].g==(g&~1)){bad=true;break;}")
R("float c0_=mg.at[g]>=0?ic(g,mg.v[mg.at[g]].lb,0)-ic(g,mg.v[mg.at[g]].lb,mg.v[mg.at[g]].ub)","float c0_=mg.at[g&~1]>=0?ic(g,mg.v[mg.at[g&~1]].lb,0)-ic(g,mg.v[mg.at[g&~1]].lb,mg.v[mg.at[g&~1]].ub)")
R("struct alignas(32) B4{ u64 w[4]; }; static inline __m256i ld(const B4&b){ return _mm256_load_si256((const __m256i*)&b); } static inline void stv(B4&b,__m256i v){ _mm256_store_si256((__m256i*)&b,v); }","struct alignas(64) B4{ u64 w[8]; }; static inline __m512i ld(const B4&b){ return _mm512_load_si512(&b); } static inline void stv(B4&b,__m512i v){ _mm512_store_si512(&b,v); }")
R("static inline bool zero(__m256i v){return _mm256_testz_si256(v,v);} static inline bool any(const B4&b){return b.w[0]|b.w[1]|b.w[2]|b.w[3];}","static inline bool zero(__m512i v){return _mm512_test_epi64_mask(v,v)==0;}")
R("for(int _k=0;_k<4;_k++)","for(int _k=0;_k<8;_k++)")
i=s.index("static const __mmask8 KT[4]"); j=s.index("int closure(int cur){")
s=s[:i]+"""inline B4 reach(int cur){ const __m512i nW=ld(Wm),UB=_mm512_andnot_si512(nW,ld(Rm)); B4 R=Mx[cur]; stv(R,_mm512_andnot_si512(nW,ld(R))); setb(R,cur); B4 q=R; clrb(q,cur);
  while(true){ __m512i a=_mm512_setzero_si512(); FORB(x,q) a=_mm512_or_si512(a,ld(Mx[x])); a=_mm512_andnot_si512(ld(R),_mm512_andnot_si512(nW,a)); if(zero(a)) return R; stv(q,a); stv(R,_mm512_or_si512(ld(R),a)); if(zero(_mm512_andnot_si512(ld(R),UB))) return R; } }
"""+s[j:]
s=s.replace("B4{{~0ull,~0ull,~0ull,~0ull}}","B4{{~0ull,~0ull,~0ull,~0ull,~0ull,~0ull,~0ull,~0ull}}")
s=re.sub(r"__m256i pv=_mm256_popcnt_epi64\((.*?)\); int pc=_mm256_extract_epi64\(pv,0\)\+_mm256_extract_epi64\(pv,1\)\+_mm256_extract_epi64\(pv,2\)\+_mm256_extract_epi64\(pv,3\);",r"int pc=_mm512_reduce_add_epi64(_mm512_popcnt_epi64(\1));",s)
s=re.sub(r"__m256i pv=_mm256_popcnt_epi64\((.*?)\); x\.mob=_mm256_extract_epi64\(pv,0\)\+_mm256_extract_epi64\(pv,1\)\+_mm256_extract_epi64\(pv,2\)\+_mm256_extract_epi64\(pv,3\);",r"x.mob=_mm512_reduce_add_epi64(_mm512_popcnt_epi64(\1));",s)
for a in ('andnot','or','and','xor'): s=s.replace(f"_mm256_{a}_si256",f"_mm512_{a}_si512")
assert '_mm256' not in s and '__m256' not in s, re.findall(r'.{30}_?mm256.{30}',s)[:5]
R("inline void playS(int g){ dec(g); setalJ(g,al[g]-1); }","inline void playS(int g){ dec(g); setalJ(g,al[g]-1); setalJ(g^1,al[g^1]-1); }")
R("if(S>256||E>65000) return 3;","if(S>512||E>65000||E%2) return 3;")
R("for(int g=0;g<E;g++)if(fr[g]<cap_[g]){uat[g]","for(int g=0;g<E;g+=2)if(fr[g]<cap_[g]){uat[g]")
R("LEMMA=2;","LEMMA=0;")
open('lp/coreR.cpp','w').write(s)
# 차례가 다르면 '승' 표시가 뒤에 깨질 수 있다(짝이 되는 단어가 근거였을 때). 그때는 닫힘을 처음부터 다시 한다.
R("else { clrb(Wm,j.i); rowx(j.i); } } Dm=s.D;","else if(j.o==-1){ clrb(Wm,j.i); rowx(j.i); } else { rowx(j.i); setb(Wm,j.i); } } Dm=s.D;")
R("inline void playS(int g){ dec(g); setalJ(g,al[g]-1); setalJ(g^1,al[g^1]-1); }","""u64 nrec=0; void reclose(){ nrec++; B4 w=Wm; FORB(y,w){ clrb(Wm,y); rowx(y); Jr.push_back({(u32)y,-2}); } Dm=B4{{0,0,0,0,0,0,0,0}}; Rm=B4{{~0ull,~0ull,~0ull,~0ull,~0ull,~0ull,~0ull,~0ull}}; Qd.clear(); Qw.clear(); for(int s=0;s<S;s++) chkD(s); }
inline void playS(int g){ bool brk=!src[g^1].empty()&&in(Dm,to[g^1]); dec(g); setalJ(g,al[g]-1); setalJ(g^1,al[g^1]-1); if(brk) reclose(); }""")
s=s.replace("abort()",'(fprintf(stderr,"abort %d\\n",__LINE__),abort())')
open('lp/coreR.cpp','w').write(s)
