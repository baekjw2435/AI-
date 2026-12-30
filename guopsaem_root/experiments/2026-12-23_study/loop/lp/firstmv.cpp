// firstmv 파일 글자 : 그 글자를 받고 이기는 상자들의 첫 수
#include <bits/stdc++.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
using namespace std; int main(int a,char**v){ int fd=open(v[1],O_RDONLY); struct stat sb; fstat(fd,&sb); const int*d=(const int*)mmap(0,sb.st_size,PROT_READ,MAP_PRIVATE,fd,0); int Y=atoi(v[2]); size_t p=1+2*(size_t)d[0]; int n=d[p++]; map<int,array<double,3>> C; int L=0; for(int j=0;j<n;j++){ int y=d[p+1],r=d[p+2],k=d[p+3]; size_t q=p+4+k; int m=d[q]; if(y==Y){ if(!r) L++; else { int g=m?d[q+1]:-9; auto&e=C[g]; e[0]++; e[1]+=k; e[2]=e[2]?min(e[2],(double)k):k; } } p=q+1+2*(size_t)m; } printf("L %d\n",L); for(auto&e:C) printf("%d %.0f %.0f %.0f\n",e.first,e.second[0],e.second[1]/e.second[0],e.second[2]); }
