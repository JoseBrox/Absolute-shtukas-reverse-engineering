// AP174: exact first/second layers on growing original-scale envelope.
// AP157 centered odd-representative congruence. No density extrapolation.
// g++ -O3 -std=c++17 -fopenmp check_c34_growing_incidence.cpp -o check
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>
using U=uint64_t; using W=__uint128_t;
struct Mod {
 U m,r;
 explicit Mod(U m):m(m),r(U((W(1)<<64)/m)){}
 U mul(U a,U b)const{U z=a*b,q=U(W(z)*r>>64),t=z-q*m;return t>=m?t-m:t;}
};
U powmod(U a,U n,U m){U b=1;while(n){if(n&1)b=W(b)*a%m;a=W(a)*a%m;n>>=1;}return b;}
U inv2(U a,U x,U p){U m=p*p;return W(x)*((m+2-(a*x)%m)%m)%m;}
U inv3(U a,U x,U p){U m=p*p*p;x=inv2(a,x,p);return W(x)*((m+2-U(W(a)*x%m))%m)%m;}
U fifth(U a){return a*a*a*a*a;}
struct Result{U tests=0;std::vector<std::pair<int,int>> first,second;};
int main(int argc,char**argv){
 int N=argc>1?std::stoi(argv[1]):50000;assert(N>=11&&N<=65535);
 std::vector<bool> prime(N+1,true);prime[0]=prime[1]=false;
 for(int p=2;p*p<=N;++p)if(prime[p])for(int j=p*p;j<=N;j+=p)prime[j]=false;
 std::vector<int> ps;for(int p=11;p<=N;++p)if(prime[p])ps.push_back(p);
 std::vector<Result> rr(ps.size());
 #pragma omp parallel for schedule(dynamic,1)
 for(int pi=0;pi<(int)ps.size();++pi){
 U p=ps[pi],M=p*p,P3=M*p;int K=1;while(fifth(K+1)<=M)++K;
 assert(2*K+2<p-1);Mod mm(M);std::vector<U> inv(p,0),sums(K,0);inv[1]=1;
 for(U a=2;a<p;++a)inv[a]=p-(p/a)*inv[p%a]%p;
 for(U a=1;a<p;a+=2){U x=inv2(a,inv[a],p);assert(a*x%M==1);U q=mm.mul(x,x),t=q;
 for(int j=0;j<K;++j){sums[j]+=t;t=mm.mul(t,q);}}
 auto& out=rr[pi];out.tests=K;
 for(int j=0;j<K;++j){assert(sums[j]%p==0);if(sums[j]%M!=0)continue;
 int k=2*(j+1);out.first.emplace_back(p,k);U centered=0,full=0;
 for(U a=1;a<p;++a){U x=inv3(a,inv[a],p);assert(W(a)*x%P3==1);U v=powmod(x,k,P3);full=(full+v)%P3;if(a%2)centered=(centered+v)%P3;}
 assert(centered%M==0&&full%M==0);assert((centered==0)==(full==0));if(centered==0)out.second.emplace_back(p,k);}
 if(p<=151){for(int j=0;j<K;++j){int k=2*(j+1);U h=0;for(U a=1;a<p;++a)h=(h+powmod(inv3(a,inv[a],p),k,P3))%P3;
 assert((h%M==0)==(sums[j]%M==0));assert((h==0)==(std::find(out.second.begin(),out.second.end(),std::make_pair(int(p),k))!=out.second.end()));}}
 }
 U tests=0,firsts=0,seconds=0;for(auto&r:rr){tests+=r.tests;firsts+=r.first.size();seconds+=r.second.size();}
 std::cout<<"N="<<N<<" primes="<<ps.size()<<" pairs="<<tests<<" first="<<firsts<<" second="<<seconds<<"\n";
 for(auto&r:rr)for(auto [p,k]:r.first)std::cout<<"first "<<p<<" "<<k<<"\n";
 for(auto&r:rr)for(auto [p,k]:r.second)std::cout<<"second "<<p<<" "<<k<<"\n";
}
