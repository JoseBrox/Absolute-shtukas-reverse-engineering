// Exact finite Smith census of the ranked-3 four-site parity-core graphic direction profiles.
#include <algorithm>
#include <array>
#include <bit>
#include <limits>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
using Z = std::int64_t;
using P = std::array<int,4>;
using E = std::array<int,2>;
using Profile = std::array<int,6>;
using Mat = std::vector<std::vector<Z>>;

std::vector<E> edges{{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
std::vector<P> parts;
std::vector<std::array<int,15>> col_actions;
std::vector<Profile> site_actions;
std::array<std::array<std::array<Mat,5>,15>,6> columns;
using Summ = std::array<int,4>;  // rational rank, number 2, number 4, number of other nonunits

Z absz(const Z& a) {assert(a!=std::numeric_limits<Z>::min());return a<0?-a:a;}
Z add(Z a,Z b){Z c;bool overflow=__builtin_add_overflow(a,b,&c);assert(!overflow);return c;}
Z sub(Z a,Z b){Z c;bool overflow=__builtin_sub_overflow(a,b,&c);assert(!overflow);return c;}
Z mul(Z a,Z b){Z c;bool overflow=__builtin_mul_overflow(a,b,&c);assert(!overflow);return c;}
std::vector<Z> smith(Mat A) {
    int n=A.size(), m=A.empty()?0:A[0].size();
    std::vector<Z> out;
    for (int k=0;k<std::min(n,m);++k) {
        int u=-1,v=-1;
        for (int i=k;i<n;++i) for(int j=k;j<m;++j)
            if(A[i][j]!=0 && (u<0 || absz(A[i][j])<absz(A[u][v]))) {u=i;v=j;}
        if(u<0) break;
        std::swap(A[u],A[k]);for(auto& row:A) std::swap(row[v],row[k]);
        while(true) {
            int i=k+1;while(i<n && A[i][k]==0)++i;
            if(i<n) {
                (void)absz(A[i][k]);Z q=A[i][k]/A[k][k];for(int j=k;j<m;++j) A[i][j]=sub(A[i][j],mul(q,A[k][j]));
                if(A[i][k]!=0)std::swap(A[i],A[k]);
                continue;
            }
            int j=k+1;while(j<m && A[k][j]==0)++j;
            if(j<m) {
                (void)absz(A[k][j]);Z q=A[k][j]/A[k][k];for(i=k;i<n;++i) A[i][j]=sub(A[i][j],mul(q,A[i][k]));
                if(A[k][j]!=0)for(auto& row:A)std::swap(row[j],row[k]);
                continue;
            }
            bool again=false;
            for(i=k+1;i<n && !again;++i)for(j=k+1;j<m;++j)
                if(absz(A[i][j])%A[k][k]!=0) {
                    for(int h=k;h<m;++h)A[k][h]=add(A[k][h],A[i][h]);
                    again=true;break;
                }
            if(!again)break;
        }
        Z a=absz(A[k][k]); if(!out.empty())assert(a%out.back()==0);out.push_back(a);
    }
    return out;
}

P canonical(P p) {
    P idx{{-1,-1,-1,-1}};int k=0;
    for(auto& a:p) {if(idx[a]<0)idx[a]=k++;a=idx[a];}
    return p;
}
int edge_id(int a,int b) { if(a>b) std::swap(a,b);return std::find(edges.begin(),edges.end(),E{{a,b}})-edges.begin();}
void setup() {
    for(int a=0;a<4;++a)for(int b=0;b<4;++b)for(int c=0;c<4;++c) {
        P p{{0,a,b,c}};if(canonical(p)==p)parts.push_back(p);
    }
    assert(parts.size()==15);
    P g{{0,1,2,3}};
    do{
        std::array<int,15> u;Profile v;
        for(int i=0;i<15;++i) {
            P p;for(int j=0;j<4;++j)p[g[j]]=parts[i][j];
            p=canonical(p);u[i]=std::find(parts.begin(),parts.end(),p)-parts.begin();assert(u[i]<15);
        }
        for(int i=0;i<6;++i)v[i]=edge_id(g[edges[i][0]],g[edges[i][1]]);
        col_actions.push_back(u);site_actions.push_back(v);
    }while(std::next_permutation(g.begin(),g.end()));
    // On each occupancy sector rows are listed as (coefficient label 1..3, binary word).
    std::array<std::array<int,48>,5> row{};std::array<int,5> n{};
    for(auto& r:row)r.fill(-1);
    for(int c=1;c<4;++c)for(unsigned w=0;w<16;++w) {
        int k=std::popcount(w);row[k][16*(c-1)+w]=n[k]++;
    }
    for(int e=0;e<6;++e)for(int p=0;p<15;++p) {
        int u=1<<edges[e][0],v=1<<edges[e][1];
        // For each block of a partition take any spanning star in the coefficient labels.
        for(int a=0;a<4;++a) {
            int b=0;while(parts[p][a]!=parts[p][b])++b;
            if(b==a)continue;
            for(unsigned w=0;w<16;++w)if(!(w&(u|v)))for(int t=0;t<2;++t) {
                int m1=t?(w|u|v):(w|u), m2=t?-1:(w|v);
                int k=std::popcount(static_cast<unsigned>(m1));std::vector<Z> c(n[k]);
                for(int x=1;x<4;++x) {
                    c[row[k][16*(x-1)+m1]]=(x==b)-(x==a);
                    if(m2>=0)c[row[k][16*(x-1)+m2]]=(x==b)-(x==a);
                }
                columns[e][p][k].push_back(c);
            }
        }
    }
}
std::array<std::vector<Z>,5> evaluate(Profile p) {
    std::array<std::vector<Z>,5> out;
    // Stored matrices are transposes; this has the same nonzero Smith factors.
    for(int k=1;k<5;++k) {
        Mat A;for(int i=0;i<6;++i)for(const auto& c:columns[i][p[i]][k])A.push_back(c);
        out[k]=smith(A);
    }
    return out;
}
int code(Profile p) {int t=0;for(int v:p)t=15*t+v;return t;}
Profile decode(int t) {Profile p;for(int i=5;i>=0;--i){p[i]=t%15;t/=15;}assert(!t);return p;}
Summ summary(const std::array<std::vector<Z>,5>& ss) {
    Summ r{};
    for(auto& s:ss)for(auto& x:s) {
        ++r[0];if(x==2)++r[1];else if(x==4)++r[2];else if(x!=1)++r[3];
    }
    return r;
}
int main(int argc,char** argv) {
    setup();int total=11390625;
    std::vector<std::uint8_t> seen(total,0);
    int visited=0,orbits=0;
    std::map<std::array<int,3>,std::array<int,2>> hist;
    std::map<std::array<int,3>,int> exemplar;
    if(argc>1)std::cout<<"# code orbit_size rank n2 n4 other\n";
    for(int t=0;t<total;++t)if(!seen[t]) {
        Profile p=decode(t);int size=0;
        for(auto& a:site_actions)for(auto& b:col_actions) {
            Profile q;for(int j=0;j<6;++j)q[j]=b[p[a[j]]];
            int u=code(q);assert(u>=t);
            if(seen[u]==0){seen[u]=1;++size;}
        }
        assert(size>0 && 576%size==0);visited+=size;++orbits;
        auto s=summary(evaluate(p));std::array<int,3> key{{s[1],s[2],s[3]}};
        if(!hist.count(key))exemplar[key]=t;
        ++hist[key][0];hist[key][1]+=size;
        if(argc>1)std::cout<<t<<" "<<size<<" "<<s[0]<<" "<<s[1]<<" "<<s[2]<<" "<<s[3]<<"\n";
    }
    assert(visited==total);
    std::cerr<<"orbits "<<orbits<<" total "<<visited<<"\n";
    for(auto& [k,v]:hist)
        std::cerr<<k[0]<<","<<k[1]<<","<<k[2]<<" "<<v[0]<<" "<<v[1]<<" example "<<exemplar[k]<<"\n";
}
