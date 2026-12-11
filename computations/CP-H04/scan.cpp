// Exact enumeration of interior splitting lifts of AHE14.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>
using ll=long long;
ll inv(ll a,ll b){ll r=a,s=b,x=1,y=0;while(s){ll q=r/s,t=r-q*s;r=s;s=t;t=x-q*y;x=y;y=t;}assert(r==1);return (x%b+b)%b;}
int main(int argc,char**argv){
 int X=argc>1?std::atoi(argv[1]):4096;assert(X>=16 && X<=10000000);
 std::vector<int> rad(X+1,1),phi(X+1),spf(X+1),d(X+1);
 std::iota(phi.begin(),phi.end(),0);
 for(int p=2;p<=X;++p)if(!spf[p])for(int j=p;j<=X;j+=p){rad[j]*=p;phi[j]-=phi[j]/p;if(!spf[j])spf[j]=p;}
 for(int n=1;n<=X;++n){if(n%2)d[n]=rad[n];else if(n%16==0)d[n]=rad[n]*(n%32==0?4:2);}
 std::vector<std::pair<int,int>> order;for(int l=1;l<=X/2;++l)if(d[l])order.push_back({d[l],l});std::sort(order.begin(),order.end());
 ll total=0,necessary=0,interior=0,lifts=0,visits=0;
 std::cout<<"# L R H j D dL dR dH\n";
 for(int h=2;h<=X;++h){if(!d[h])continue;
  if(h%2==0) total+=phi[h]/2;
  else {std::vector<std::pair<int,int>> ds={{1,1}};int n=h;while(n>1){int p=spf[n];while(n%p==0)n/=p;int sz=ds.size();for(int i=0;i<sz;++i)ds.push_back({ds[i].first*p,-ds[i].second});}for(auto [k,mu]:ds)total+=(ll)mu*((h-1)/16/k);}
  int D=h/d[h];if(D<2)continue;
  for(auto [dl,l]:order){if(dl>=D)break;++visits;if(l>h/2)continue;int r=h-l,dr=d[r];if(!dr||dl+dr>D||std::gcd(l,h)!=1)continue;
   assert(std::gcd(dl,dr)==1 && h%d[h]==0 && l%dl==0 && r%dr==0);++necessary;
   ll j=dr==1?0:ll(dl)*((ll(D)*inv(dl,dr))%dr);ll step=ll(dl)*dr;assert(j>=0&&j<step);if(!j)j=step;
   if(j>=D)continue;
   ++interior;
   for(;j<D;j+=step){assert(j%dl==0&&(D-j)%dr==0);++lifts;std::cout<<l<<' '<<r<<' '<<h<<' '<<j<<' '<<D<<' '<<dl<<' '<<dr<<' '<<d[h]<<'\n';}
  }
 }
 std::cerr<<"Hmax "<<X<<" eligible "<<total<<" necessary "<<necessary<<" interior triples "<<interior<<" interior lifts "<<lifts<<" visited radical candidates "<<visits<<'\n';
}
