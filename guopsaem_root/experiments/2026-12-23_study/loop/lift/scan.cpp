// 증명서를 흘려 읽으며 (글자,답)별 상자 수, 글자별로 '위 한계 0'으로 막은 묶음, 자식이 가는 묶음을 센다. 판정은 하지 않는다.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <map>
#include <string>
#include <fstream>
#include <sstream>
#include <iostream>
using namespace std;
int main(int c,char**v){ // scan 이름.grp 이름.syl < cert
 vector<vector<string>> G; {ifstream f(v[1]); string l; while(getline(f,l)){stringstream s(l); vector<string> g; string w; while(s>>w) g.push_back(w); if(g.size()) G.push_back(g);}}
 vector<string> S; {ifstream f(v[2]); string w; while(f>>w) S.push_back(w);}
 int n=G.size(),m=S.size(); vector<string> A(n); for(int i=0;i<n;i++) A[i]=G[i][0].substr(0,3);
 vector<array<long,2>> cnt(m,{0,0}); vector<long> hi0(n,0), childW(n,0), childL(n,0), hi0L(n,0), hipart(n,0);
 map<string,vector<int>> by; for(int i=0;i<n;i++) by[A[i]].push_back(i);
 char*buf=0; size_t cap=0; ssize_t len; long N=0,mxid=-1,nonmono=0,selfref=0; long bad=0;
 while((len=getline(&buf,&cap,stdin))>0){ char*p=buf; long id=strtol(p,&p,10); int s=strtol(p,&p,10),a=strtol(p,&p,10),k=strtol(p,&p,10); N++; if(id!=mxid+1) nonmono++; mxid=id; cnt[s][a]++;
  for(int i=0;i<k;i++){int g=strtol(p,&p,10); p++; int lo=strtol(p,&p,10); p++; int h=strtol(p,&p,10); if(h==0){hi0[g]++; if(a==0) hi0L[g]++;} else if(h>0) hipart[g]++; if(h>=0&&h<lo) bad++;}
  while(*p==' ')p++; if(*p!='|'){bad++;continue;} p++;
  while(1){while(*p==' ')p++; if(*p=='\n'||!*p)break; int g=strtol(p,&p,10); p++; long ch=strtol(p,&p,10); if(ch==id) selfref++; (a?childW:childL)[g]++;}
 }
 printf("N %ld 번호순서깨짐 %ld 자기참조 %ld 이상 %ld\n",N,nonmono,selfref,bad);
 for(int i=0;i<m;i++) if(cnt[i][0]||cnt[i][1]) printf("L %s %ld %ld\n",S[i].c_str(),cnt[i][0],cnt[i][1]);
 for(int g=0;g<n;g++) printf("G %d %s hi0 %ld hi0L %ld part %ld childL %ld childW %ld\n",g,G[g][0].c_str(),hi0[g],hi0L[g],hipart[g],childL[g],childW[g]);
}
