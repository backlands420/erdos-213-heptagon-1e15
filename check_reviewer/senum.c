/* senum d M k : all u in (d, 2M] with u^2 - k s^2 = d^2, by direct enumeration of s (no g/c1/c2 split). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
int main(int argc,char**argv){
  u64 d=strtoull(argv[1],0,10),M=strtoull(argv[2],0,10),k=strtoull(argv[3],0,10); u64 U=2*M;
  u128 lim=(u128)U*U-(u128)d*d; u64 smax=(u64)sqrtl((long double)(lim/k)); while((u128)k*smax*smax>lim)smax--; while((u128)k*(smax+1)*(smax+1)<=lim)smax++;
  const int mods[4]={64,63,65,11}; char *tab[4]; u64 r[4],inc[4],k2[4];
  for(int i=0;i<4;i++){int m=mods[i]; tab[i]=calloc(m,1); for(int x=0;x<m;x++) tab[i][(x*x)%m]=1;
    r[i]=(u64)(((u128)d*d+k)%m); inc[i]=(3*(k%m))%m; k2[i]=(2*(k%m))%m;}  /* r = N(1) mod m, inc = k(2s+1) for s=1 */
  u64 found=0;
  for(u64 s=1;s<=smax;s++){
    if(tab[0][r[0]]&&tab[1][r[1]]&&tab[2][r[2]]&&tab[3][r[3]]){
      u128 N=(u128)d*d+(u128)k*s*s; u64 x=(u64)sqrtl((long double)N); while((u128)x*x>N)x--; while((u128)(x+1)*(x+1)<=N)x++;
      if((u128)x*x==N && x>d && x<=U){printf("%llu\n",x);found++;}
    }
    for(int i=0;i<4;i++){u64 m=mods[i]; r[i]+=inc[i]; if(r[i]>=m)r[i]-=m; inc[i]+=k2[i]; if(inc[i]>=m)inc[i]-=m;}
  }
  fprintf(stderr,"k %llu smax %llu found %llu\n",k,smax,found);
}
