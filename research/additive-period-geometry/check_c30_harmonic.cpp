#include <cstdio>
#include <cstdint>
#include <vector>
using u64=uint64_t;using u128=__uint128_t;
static u64 mul(u64 a,u64 b,u64 m){return (u128)a*b%m;}
static u64 power(u64 a,int n,u64 m){u64 r=1;for(;n;n>>=1,a=mul(a,a,m))if(n&1)r=mul(r,a,m);return r;}
int main(){const int B=20000,K=64;std::vector<bool> prime(B+1,true);prime[0]=prime[1]=false;for(int a=2;a*a<=B;a++)if(prime[a])for(int j=a*a;j<=B;j+=a)prime[j]=false;
int np=0,n1=0,n2=0,n=0;for(int p=K+4;p<=B;p++)if(prime[p]){np++;u64 m=(u64)p*p,m3=m*p;std::vector<u64> inv(p),sum(K/2+1);inv[1]=1;for(int a=2;a<p;a++)inv[a]=p-(u64)(p/a)*inv[p%a]%p;
for(int a=1;a<p;a++){u64 b=inv[a];b=b*((2+m-a*b%m)%m)%m;u64 c=b*b%m,v=1;for(int j=1;j<=K/2;j++){v=v*c%m;sum[j]+=v;if(sum[j]>=m)sum[j]-=m;}}
for(int j=1;j<=K/2;j++){n++;if(sum[j]%p) return 2;if(sum[j])continue;n1++;u64 S=0;for(int a=1;a<p;a++){u64 b=inv[a];b=mul(b,(2+m3-mul(a,b,m3))%m3,m3);b=mul(b,(2+m3-mul(a,b,m3))%m3,m3);S=(S+power(b,2*j,m3))%m3;}if(S%m) return 3;if(!S){n2++;printf("deep %d %d\n",p,2*j);}}}
printf("primes %d pairs %d positive %d high >=2 %d\n",np,n,n1,n2);}
