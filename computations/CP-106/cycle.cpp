// g++ -O3 -std=c++17 cycle.cpp -lgmpxx -lgmp -o cycle
#include <gmpxx.h>
#include <vector>
#include <cassert>
#include <algorithm>
#include <iostream>
using Z=mpz_class;
using Mat=std::vector<std::vector<Z>>;
Mat zero(int n){return Mat(n,std::vector<Z>(n));}
Z bin(unsigned n,int k){
    Z x=0;
    if(k>=0 && unsigned(k)<=n)mpz_bin_uiui(x.get_mpz_t(),n,k);
    return x;
}
Mat times(const Mat &A, const Mat &B){
    int n=A.size(); Mat C=zero(n);
    for(int i=0;i<n;++i)for(int j=0;j<n;++j)for(int l=0;l<n;++l)
        mpz_addmul(C[i][j].get_mpz_t(),A[i][l].get_mpz_t(),B[l][j].get_mpz_t());
    return C;
}
// Fraction-free elimination with row interchanges. Report absolute value.
Z determinant(Mat A){
    int n=A.size();
    Z prev=1;
    for(int i=0;i<n-1;++i){
        int r=i;
        while(r<n && A[r][i]==0)++r;
        assert(r<n);
        if(i!=r) std::swap(A[i],A[r]);
        for(int k=i+1;k<n;++k)for(int j=i+1;j<n;++j){
            A[k][j]*=A[i][i];
            mpz_submul(A[k][j].get_mpz_t(),A[k][i].get_mpz_t(),A[i][j].get_mpz_t());
            mpz_divexact(A[k][j].get_mpz_t(),A[k][j].get_mpz_t(),prev.get_mpz_t());
        }
        prev=A[i][i];
    }
    return abs(A.back().back());
}
Z factor(int N,int m,int t){
    Mat A=zero(t+1),B=A;
    for(int i=0;i<=t;++i)for(int j=0;j<=t;++j){
        A[i][j]=bin(m-i,j-i); if((j+i)%2) A[i][j]=-A[i][j];
        B[i][j]=bin(i,j);
    }
    Mat G=times(A,B);
    Mat F=times(times(G,G),G);
    for(int i=0;i<=t;++i)for(int j=0;j<=t;++j){
        F[i][j]*=(N%2 ? -2:2);
        if(i==j) F[i][j]+=1;
    }
    Z value=determinant(F);
    assert(value%2==1);
    return value;
}
int main(int argc,char** argv){
    int N=argc>1?std::stoi(argv[1]):4096;
    int a=argc>2?std::stoi(argv[2]):2016;
    int T=argc>3?std::stoi(argv[3]):64;
    assert(2*a<N && T<=a);
    Z d=Z(1)<<N,k=0,bits=0;
    for(int j=0;j<=a;++j) k+=bin(N,j);
    std::cout<<"N="<<N<<" a="<<a<<" T="<<T<<" floor(1e6*alpha)="<<1000000*k/d<<"\n";
    for(int t=0;t<=T;++t){
        int j=a-t, m=N-2*j;
        Z val=factor(N,m,t),mult=bin(N,j)-bin(N,j-1);
        unsigned l=mpz_sizeinbase(val.get_mpz_t(),2)-1;
        bits+=mult*l;
        std::cout<<t<<" "<<l<<" "<<val%1000000007<<" "<<1000000*bits/d<<std::endl;
    }
    if(argc==1) assert(6*k<=d && bits>8*d);
}
