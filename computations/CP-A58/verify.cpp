// A58 exact binary lifts at the actual mod-64 elliptic refinement.
#include <array>
#include <vector>
#include <iostream>
#include <cassert>
#include <fstream>
#include <cstdint>
using namespace std;
using G=array<int,4>; using K=array<int,6>; using V=array<int,5>; using R=array<array<int,5>,5>;
const int M=64; const G I{1,0,0,1};
const V mods{16,32,64,64,32}, low{16,32,32,32,32}; const K steps{2,8,8,1,1,1}, oldsteps{2,4,4,1,1,1};
const int AV[6][5]={{8,0,0,0,24},{0,16,8,16,4},{4,0,8,0,0},{4,0,8,0,0},{8,0,0,0,8},{4,0,8,0,0}};
const int BV[5][5]={{4,0,0,0,1},{0,0,0,0,0},{4,8,8,0,0},{4,0,8,8,0},{5,0,0,0,0}}; // lower, sign, first 5, second 5, upper
int det(const G&g){return g[0]*g[3]-g[1]*g[2];}
int mod(long long x,int n){return (x%n+n)%n;}
G mm(const G&g,const G&h,int n){return {mod(g[0]*h[0]+g[1]*h[2],n),mod(g[0]*h[1]+g[1]*h[3],n),mod(g[2]*h[0]+g[3]*h[2],n),mod(g[2]*h[1]+g[3]*h[3],n)};}
int idx(const G&g,int n){assert(g[0]%2==1&&g[1]%2==0&&g[2]%2==0&&g[3]%4==1);return (((g[0]/2)*(n/2)+g[1]/2)*(n/2)+g[2]/2)*(n/4)+g[3]/4;}
int inv(int a,int n){for(int b=1;b<n;b+=2)if(mod(a*b,n)==1)return b;assert(false);return 0;}
G red(G g,int n){for(auto &a:g)a=mod(a,n);return g;}
int pw(int a,int e){int r=1;while(e--)r*=a;return r;}
int bin(int n,int k){if(k<0||k>n)return 0;int r=1;for(int j=1;j<=k;j++)r=r*(n-j+1)/j;return r;}
R primal(const G&g,int n){R A{};auto [a,b,c,d]=g;int q=det(g);for(int i=0;i<5;i++)for(int j=0;j<5;j++){long long x=0;for(int k=max(0,i-j);k<=min(i,4-j);k++)x+=(long long)bin(4-j,k)*bin(j,i-k)*pw(a,4-j-k)*pw(c,k)*pw(b,j-i+k)*pw(d,i-k);A[i][j]=mod(q*x,n);}return A;}
V encode(V x){return {x[0],x[1],x[1]+x[2],x[3]+4*x[4],x[4]};}
V decode(V x){return {x[0],x[1],x[2]-x[1],x[3]-4*x[4],x[4]};}
R mixed(const G&g){auto R0=primal(g,64);R B{};for(int j=0;j<5;j++){V e{};e[j]=1;e=decode(e);V v{};for(int i=0;i<5;i++)for(int l=0;l<5;l++)v[i]+=R0[i][l]*e[l];v=encode(v);for(int i=0;i<5;i++)B[i][j]=mod(v[i],mods[i]);}return B;}
V apply(const R&R0,const V&x,const V&n){V v{};for(int i=0;i<5;i++){for(int j=0;j<5;j++)v[i]+=R0[i][j]*x[j];v[i]=mod(v[i],n[i]);}return v;}
K eps6(const G&g){auto [a,b,c,d]=g;int q=mod(det(g),8);return {int(q==3||q==5),mod(c/2+2*((a-1)/2)*(1-(c/2)%2),4),mod(b/2+2*((d-1)/2)*(1-(b/2)%2),4),0,0,0};}
vector<array<int,2>> phases(2048);
K eps(const G&g){K k=eps6(g);auto e=phases[idx(red(g,16),16)];k[1]=e[0];k[2]=e[1];return k;}
struct El {G g=I;K k{};V v{};};
int ch(const El&X){int c=(mod(det(X.g),4)==3);for(int i=0;i<6;i++)c|=(X.k[i]%2)<<(i+1);return c;}
vector<R> actions;
int cup(int c,int d,uint64_t mask){int bit=0,k=11;for(int i=0;i<7;i++)for(int j=i;j<7;j++,k++)if((mask>>k&1)&&(c>>i&1)&&(d>>j&1))bit^=1;return bit;}
uint64_t solC=0x142001000ULL,solA=0x16181006ULL;
El mul0(const El&X,const El&Y){El Z;Z.g=mm(X.g,Y.g,32);for(int i=0;i<6;i++)Z.k[i]=mod(X.k[i]+det(X.g)*Y.k[i],32);V d=apply(primal(X.g,32),Y.v,V{32,32,32,32,32});for(int i=0;i<5;i++)Z.v[i]=mod(X.v[i]+d[i],32);return Z;}
El mul(const El&X,const El&Y){El Z;Z.g=mm(X.g,Y.g,M);for(int i=0;i<6;i++)Z.k[i]=mod(X.k[i]+det(X.g)*Y.k[i],M);V d=apply(actions[idx(X.g,M)],Y.v,mods);for(int i=0;i<5;i++)Z.v[i]=mod(X.v[i]+d[i],mods[i]);int c=ch(X),e=ch(Y);Z.v[2]^=32*cup(c,e,solC);Z.v[3]^=32*cup(c,e,solA);return Z;}
array<G,5> gs(int n){return {G{1,0,2,1},G{n-1,0,0,1},G{5,0,0,1},G{1,0,0,5},G{1,2,0,1}};}
array<int,5> ord(int n){return {n/2,2,n/4,n/4,n/2};}
vector<El> normals0(32768), normals(524288);
array<vector<El>,5> pow0,pows;
array<vector<El>,6> ts;
void init0(){auto gg=gs(32);auto o=ord(32);for(int j=0;j<5;j++){El h;h.g=gg[j];h.k=eps6(h.g);for(int i=0;i<5;i++)h.v[i]=BV[j][i];pow0[j].push_back(El{});for(int i=1;i<=o[j];i++)pow0[j].push_back(mul0(pow0[j].back(),h));}int count=0;for(int i=0;i<o[0];i++)for(int s=0;s<o[1];s++)for(int u=0;u<o[2];u++)for(int v=0;v<o[3];v++)for(int j=0;j<o[4];j++){El z=mul0(mul0(mul0(mul0(pow0[0][i],pow0[1][s]),pow0[2][u]),pow0[3][v]),pow0[4][j]);normals0[idx(z.g,32)]=z;count++;}assert(count==32768);}
V beta(const G&g,const K&k){const El&z=normals0[idx(red(g,32),32)];V v=z.v;for(int i=0;i<6;i++){int t=mod(k[i]-z.k[i],32);assert(t%oldsteps[i]==0);for(int j=0;j<5;j++)v[j]=mod(v[j]+(t/oldsteps[i])*AV[i][j],32);}return v;}
V bp(const G&g,const K&k){V v=beta(g,k);int c=ch(El{g,k,{}});auto q=[&](int i){return (c>>i)&1;};v[2]=mod(v[2]+16*(q(1)^q(2)^q(4)^q(5)),32);v[3]=mod(v[3]+16*q(1),32);v[4]=mod(v[4]+16*q(6),32);return v;}
El make(G g,K k,int i){V v=encode(bp(g,k));for(int j=0;j<5;j++)v[j]=mod(v[j],mods[j]);v[2]^=32*((solC>>i)&1);v[3]^=32*((solA>>i)&1);return {g,k,v};}
El full(const G&g,const K&k){El z=normals[idx(g,M)];int d=inv(det(g),M);for(int i=0;i<6;i++){int x=mod((k[i]-z.k[i])*d,M);assert(x%steps[i]==0); // append all translations to ORIGINAL normal; updates of k don't affect other coordinates
 z=mul(z,ts[i][x/steps[i]]);
 }assert(z.g==g&&z.k==k);return z;}
void equal(const El&x,const El&y){assert(x.g==y.g&&x.k==y.k&&x.v==y.v);}
int main(int argc,char**argv){assert(argc==2);ifstream f(argv[1]);for(int i=0;i<2048;i++){int a,b,c,d,l,m;f>>a>>b>>c>>d>>l>>m;assert(f);phases[idx({a,b,c,d},16)]={l,m};}init0();actions.resize(524288);long long actionChecks=0;for(int a=1;a<M;a+=2)for(int b=0;b<M;b+=2)for(int c=0;c<M;c+=2)for(int d=1;d<M;d+=4){G g{a,b,c,d};auto A=mixed(g);for(int i=0;i<5;i++)for(int j=0;j<5;j++){assert(mod(A[i][j]*mods[j],mods[i])==0);actionChecks++;}actions[idx(g,M)]=A;}
 auto gg=gs(M);auto o=ord(M);array<El,5> sg;array<El,6> tr;for(int i=0;i<6;i++){K k{};k[i]=steps[i];tr[i]=make(I,k,i);ts[i].push_back(El{});for(int j=1;j<=M/steps[i];j++)ts[i].push_back(mul(ts[i].back(),tr[i]));equal(ts[i].back(),El{});}for(int i=0;i<5;i++){sg[i]=make(gg[i],eps(gg[i]),6+i);pows[i].push_back(El{});for(int j=1;j<=o[i];j++)pows[i].push_back(mul(pows[i].back(),sg[i]));}
 vector<bool> seen(524288,false);int count=0;for(int i=0;i<o[0];i++)for(int s=0;s<o[1];s++)for(int u=0;u<o[2];u++)for(int v=0;v<o[3];v++)for(int j=0;j<o[4];j++){El z=mul(mul(mul(mul(pows[0][i],pows[1][s]),pows[2][u]),pows[3][v]),pows[4][j]);int id=idx(z.g,M);assert(!seen[id]);seen[id]=true;normals[id]=z;V w=encode(bp(z.g,z.k));for(int t=0;t<5;t++)assert(mod(z.v[t]-w[t],low[t])==0);count++;}assert(count==524288);
 long long edges=0;for(const El&z:normals)for(const El&h:sg){El Y=mul(z,h);equal(Y,full(Y.g,Y.k));edges++;}
 int comm=0,conj=0;for(int i=0;i<6;i++)for(int j=0;j<i;j++){equal(mul(tr[i],tr[j]),mul(tr[j],tr[i]));comm++;}for(const El&h:sg)for(const El&t:tr){El y=mul(h,t);equal(y,full(y.g,y.k)); // also test left translation normalisation explicitly
 El v=mul(t,h);equal(v,full(v.g,v.k));conj+=2;}
 cout<<"matrices "<<count<<", quotient action checks "<<actionChecks<<", full section edges "<<edges<<", translation commutations "<<comm<<", translation/section checks "<<conj<<"; all passed\n";
}
