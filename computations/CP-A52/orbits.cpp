#include <array>
#include <vector>
#include <map>
#include <iostream>
#include <set>
#include <algorithm>
using namespace std;using G=array<int,4>;using V=array<int,5>;using M=array<V,5>;struct E{G g;M a;};
int mod(int x){return x&15;}
G mul(G x,G y){return {mod(x[0]*y[0]+x[1]*y[2]),mod(x[0]*y[1]+x[1]*y[3]),mod(x[2]*y[0]+x[3]*y[2]),mod(x[2]*y[1]+x[3]*y[3])};}
G inv(G x){int z=mod(x[0]*x[3]-x[1]*x[2]),y=1;while(mod(z*y)!=1)y+=2;return{mod(y*x[3]),mod(-y*x[1]),mod(-y*x[2]),mod(y*x[0])};}
M rho(G g){auto[a,b,c,d]=g;M m{};for(int j=0;j<5;j++){V v{1,0,0,0,0};for(int z=0;z<4;z++){int x=z<4-j?a:b,y=z<4-j?c:d;V w{};for(int k=0;k<=z;k++){w[k]+=x*v[k];w[k+1]+=y*v[k];}for(int k=0;k<5;k++)v[k]=mod(w[k]);}for(int k=0;k<5;k++)m[j][k]=mod((a*d-b*c)*v[k]);}return m;}
V act(V v,M m){V w{};for(int j=0;j<5;j++){int t=0;for(int k=0;k<5;k++)t+=v[k]*m[j][k];w[j]=mod(t);}return w;}
int key(V v){int x=0;for(int i=0;i<5;i++)x|=(v[i]>>1)<<(3*i);return x;}
V vec(int x,int r){V v;for(int i=0;i<5;i++)v[i]=2*((x>>(3*i))&7)+((r>>i)&1);return v;}
G frame(G x,int p,int s){G B=(p==3?G{0,1,1,0}:p==5||p==43?G{0,1,1,-1}:G{1,0,0,1});B=mul(B,{1,0,0,s});G g=mul(mul(inv(B),x),B);if(g[3]%4!=1)for(int&i:g)i=mod(-i);return g;}
vector<int> locf(const vector<V>&O,int p,int s){M F=rho(frame({p,0,0,1},p,s)),I=rho(frame({1,2,0,1},p,s));map<V,int> idx;for(int j=0;j<O.size();j++)idx[O[j]]=j;vector<bool>seen(O.size());vector<int>fs;for(int i=0;i<O.size();i++){if(seen[i])continue;vector<int>q{i};seen[i]=1;for(int k=0;k<q.size();k++)for(M*m:{&F,&I}){int j=idx.at(act(O[q[k]],*m));if(!seen[j]){seen[j]=1;q.push_back(j);}}int e=1;V v=act(O[i],I);while(v!=O[i]){v=act(v,I);e++;}if(q.size()%e)throw 1;fs.push_back(q.size()/e);}return fs;}
int main(){vector<E> gs;for(int a=1;a<16;a+=2)for(int b=0;b<16;b+=2)for(int c=0;c<16;c+=2)for(int d=1;d<16;d+=4){G g{a,b,c,d};gs.push_back({g,rho(g)});}auto jcond=[](G g){auto[a,b,c,d]=g;return c%8==0&&mod(a*a)==1&&(b/2)%2==((a*d-b*c-1)/2&1);};
vector<V> Jorbit;V jrow{0,0,0,1,4};{set<V> s;for(auto e:gs)s.insert(act(jrow,e.a));Jorbit=vector<V>(s.begin(),s.end());}
for(int r:{8,2,10}){vector<bool>seen(32768);map<int,int>hist,pass,contained,remain;int total=0;vector<V> ex;for(int x=0;x<32768;x++){if(seen[x])continue;V v=vec(x,r);set<V>ss;vector<int>H;for(int i=0;i<gs.size();i++){V w=act(v,gs[i].a);ss.insert(w);if(w==v)H.push_back(i);}vector<V>O(ss.begin(),ss.end());for(V w:O)seen[key(w)]=1;hist[O.size()]++;total++;
 bool ok=true;for(int p:{5,7,17,43}){bool any=false;for(int s:{1,3}){auto fs=locf(O,p,s);for(int f:fs)if(f%2)any=true;}if(!any){ok=false;break;}}
 if(!ok)continue;pass[O.size()]++;
 bool ct=false;for(V w:Jorbit){bool all=true;for(int i:H)if(act(w,gs[i].a)!=w){all=false;break;}if(all){ct=true;break;}}
 if(ct)contained[O.size()]++;else{remain[O.size()]++;if(ex.size()<15)ex.push_back(v);}
 }cout<<"res "<<r<<" total "<<total<<"\n";auto show=[](const char*n,map<int,int> h){cout<<n<<" ";for(auto [k,v]:h)cout<<k<<":"<<v<<" ";cout<<"\n";};show("all",hist);show("pass",pass);show("contained",contained);show("remain",remain);for(auto v:ex){for(int i:v)cout<<i<<",";cout<<"\n";}}
}
