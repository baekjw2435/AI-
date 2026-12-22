// raw exhaustive search straight from the rules: words (<=64), each used once, no reductions. stdin: utf-8 lines "holder word word ..."
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
int conv(int s){int o=s-0xAC00,i=o/588,r=o%588,v=r/28; if(i==5&&(v==2||v==6||v==7||v==12||v==17||v==20))return 0xAC00+11*588+r;
 if(i==5&&(v==0||v==1||v==8||v==11||v==13||v==18))return 0xAC00+2*588+r; if(i==2&&(v==6||v==12||v==17||v==20))return 0xAC00+11*588+r; return -1;}
vector<int> F,L; int m; long n,cap; bool capd; struct H{size_t operator()(const pair<U,int>&p)const{U x=p.first*0x9E3779B97F4A7C15ULL^(U)p.second*0xC2B2AE3D27D4EB4FULL;x^=x>>29;x*=0xBF58476D1CE4E5B9ULL;return x^(x>>32);}};
unordered_map<pair<U,int>,char,H> M;
int win(U used,int h){ auto k=make_pair(used,h); auto it=M.find(k); if(it!=M.end())return it->second; if(++n>cap){capd=true;return 0;}
 int c=conv(h),r=0; for(int i=0;i<m&&!r;i++) if(!(used>>i&1)&&(F[i]==h||F[i]==c)){ if(!win(used|1ULL<<i,L[i])) r=1; if(capd)return 0;} M[k]=r; return r;}
vector<int> dec(const string&s){vector<int> v; for(size_t i=0;i+2<s.size()+0;i+=3) v.push_back(((s[i]&15)<<12)|((s[i+1]&63)<<6)|(s[i+2]&63)); return v;}
int main(int a,char**b){cap=atol(b[1]); string ln; while(getline(cin,ln)){istringstream is(ln);string t;is>>t;int h=dec(t)[0];F.clear();L.clear();while(is>>t){auto d=dec(t);F.push_back(d[0]);L.push_back(d.back());} m=F.size(); if(m>64){puts("?");continue;} M.clear();n=0;capd=false;int r=win(0,h);puts(capd?"?":r?"W":"L");}}
