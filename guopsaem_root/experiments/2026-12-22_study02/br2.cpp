// dead-syllable reduction as evaluator, plus a shallow exhaustive look-ahead. groups of twin words with counts.
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; int K,E; vector<V> src,outE; V tgt; 
char red(int st,V c){ // 1: receiver wins, 0: receiver loses, 2 unknown ; c is modified copy
  static vector<char> R,dead; static V q,outc,loops,doors,ld; R.resize(K); dead.resize(K);
  for(;;){ fill(R.begin(),R.end(),0); q.clear(); q.push_back(st); R[st]=1; for(size_t i=0;i<q.size();i++) for(int e:outE[q[i]]) if(c[e]&&!R[tgt[e]]){R[tgt[e]]=1;q.push_back(tgt[e]);}
    outc.assign(K,0);loops.assign(K,0);doors.assign(K,0);ld.assign(K,0); fill(dead.begin(),dead.end(),0);
    for(int e=0;e<E;e++) if(c[e]){ int rs=0; bool lp=false; for(int s:src[e]) if(R[s]){rs++; outc[s]+=c[e]; if(s==tgt[e]) lp=true;} if(!rs){c[e]=0;continue;} if(lp){loops[tgt[e]]+=c[e]; if(rs==1) ld[tgt[e]]+=c[e];} else doors[tgt[e]]+=c[e]; }
    if(!outc[st]) return 0; bool any=false;
    for(int e=0;e<E;e++) if(c[e]&&!outc[tgt[e]]) for(int s:src[e]) if(R[s]){ if(s==st) return 1; dead[s]=1; any=true; }
    if(loops[st]==1&&ld[st]==1&&doors[st]==0) return 1;
    for(int s:q) if(s!=st&&loops[s]==1&&ld[s]==1&&doors[s]==1){dead[s]=1;any=true;}
    if(!any) return 2; for(int e=0;e<E;e++) if(c[e]&&dead[tgt[e]]) c[e]=0; } }
long cnt=0; int SON,G1,G2,G3;
char val(int s,V&c,int d){ cnt++; if(s==SON&&(!c[G1]||(c[G2]&&c[G3]))) return 0; char r=red(s,c); if(r!=2||!d) return r; bool all=true; for(int e:outE[s]) if(c[e]){ c[e]--; char x=val(tgt[e],c,d-1); c[e]++; if(x==0) return 1; if(x==2) all=false; } return all?0:2; }
int main(int a,char**b){ int cur,D=atoi(b[1]),part=atoi(b[2]),parts=atoi(b[3]); cin>>K>>E>>cur; src.resize(E);tgt.resize(E);V c(E);outE.resize(K); vector<string> nm(E);
  for(int e=0;e<E;e++){int n;cin>>n;src[e].resize(n);for(int&s:src[e]){cin>>s;outE[s].push_back(e);}cin>>tgt[e]>>c[e]>>nm[e];}
  for(int e=0;e<E;e++){ if(nm[e]=="슨몽"){G1=e;SON=src[e][0];} if(nm[e]=="몽꾼")G2=e; if(nm[e]=="둑슨")G3=e; } if(nm[G1]!="슨몽"||nm[G2]!="몽꾼"||nm[G3]!="둑슨") return 9;
  int i=0; for(int x:outE[cur]) if(c[x]){ if(i++%parts!=part) continue; c[x]--; int s=tgt[x]; char r=val(s,c,D+1); if(r!=2){ printf("%s: 받은 사람 %s\n",nm[x].c_str(),r?"승":"패"); c[x]++; continue; }
    int n=0,l=0,w=0,t=0,tl=0,tw=0; string L,W,T; for(int y:outE[s]) if(c[y]){ n++; c[y]--; char v=val(tgt[y],c,D); if(v==1){l++;L+=nm[y]+" ";} else if(v==0){w++;W+=nm[y]+" ";} else for(int z:outE[tgt[y]]) if(c[z]){ t++; c[z]--; char u=val(tgt[z],c,1); if(u==1){tl++; T+=nm[y]+"→"+nm[z]+" ";} if(u==0){tw++;} c[z]++; } c[y]++; }
    printf("%s: B 응수 %d 지는 응수 %d [%s] 이기는 응수 %d | 셋째 수 %d 중 지는 수 %d 이기는 수 %d [%s]\n",nm[x].c_str(),n,l,L.c_str(),w,t,tl,tw,T.c_str()); fflush(stdout); c[x]++; } }
