/* brute.c kfile d M Ulo Uhi : for every u in [Ulo,Uhi] compute core((u-d)(u+d)) by a segmented sieve over
   n in [Ulo-d, Uhi+d] (independent of gpell/gen213), look up v's with the same core, print pairs (a,b), a,b<=M. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
typedef struct {u64 k,v;} KV;
static int cmp(const void*a,const void*b){u64 x=((KV*)a)->k,y=((KV*)b)->k;return x<y?-1:x>y;}
static u64 gcd(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); u64 d=strtoull(argv[2],0,10),M=strtoull(argv[3],0,10),Ulo=strtoull(argv[4],0,10),Uhi=strtoull(argv[5],0,10);
  if(Ulo<d+1)Ulo=d+1; if(Uhi>2*M)Uhi=2*M;
  KV*T=malloc(sizeof(KV)*200000); int nt=0; while(fscanf(f,"%llu %llu",&T[nt].k,&T[nt].v)==2) nt++; qsort(T,nt,sizeof(KV),cmp);
  u64 kmax=T[nt-1].k;
  u64 lo=Ulo-d, hi=Uhi+d, L=hi-lo+1;
  u64 P=1; while((u128)(P+1)*(P+1)<=hi) P++;          /* sieve primes up to floor(sqrt(hi)) */
  char*comp=calloc(P+1,1); u64*rem=malloc(L*8),*core=malloc(L*8);
  for(u64 i=0;i<L;i++){rem[i]=lo+i;core[i]=1;}
  for(u64 p=2;p<=P;p++){ if(comp[p])continue; for(u64 q=p*p;q<=P;q+=p)comp[q]=1;
    u64 s=(lo+p-1)/p*p; for(u64 n=s;n<=hi;n+=p){u64 i=n-lo; int e=0; while(rem[i]%p==0){rem[i]/=p;e^=1;} if(e)core[i]*=p;} }
  for(u64 i=0;i<L;i++) if(rem[i]>1) core[i]*=rem[i];
  u64 cnt=0,nu=0;
  for(u64 u=Ulo;u<=Uhi;u++){ u64 c1=core[u-d-lo], c2=core[u+d-lo], g=gcd(c1,c2); u128 k=(u128)(c1/g)*(c2/g);
    if(k>kmax) continue; u64 kk=(u64)k;
    int a0=0,b0=nt-1; while(a0<b0){int m=(a0+b0)/2; if(T[m].k<kk)a0=m+1; else b0=m;} if(T[a0].k!=kk) continue;
    nu++;
    for(int j=a0;j<nt&&T[j].k==kk;j++){u64 v=T[j].v; if((u+v)&1)continue; u64 a=(u+v)/2,b=(u-v)/2; if(b<1||a>M)continue;
      printf("%llu %llu\n",a,b); cnt++; if(v){printf("%llu %llu\n",b,a);cnt++;} } }
  fprintf(stderr,"window [%llu,%llu] u-hits %llu pairs %llu\n",Ulo,Uhi,nu,cnt);
}
