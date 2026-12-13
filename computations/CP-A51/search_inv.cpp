// Bounded inverse-variable norm-form search, with odd 43-adic valuation.
#include <boost/multiprecision/cpp_int.hpp>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;using boost::multiprecision::cpp_int;
int main(int argc,char**argv){long L=argc>1?atol(argv[1]):40;long count=0,smooth=0;vector<int>P={2,3,5,7,17,43};for(long c=1;c<=L;c++)for(long d=1;d<=L;d++)for(long a=-12*L;a<=12*L;a++){int n43=0;for(int e:{-1,1})for(int f:{-1,1})n43+=((a+12*e*c+12*f*d)%43==0);if(n43%2==0)continue;for(long b=1;b<=L;b++){if(b%43==0||gcd(gcd(gcd(c,d),abs(a)),b)>1)continue;long a2=a*a,b2=b*b,c2=c*c,d2=d*d;cpp_int E0=a2+144*(c2-d2),E2=b2+c2+d2;cpp_int p0=E0*E0-4*cpp_int(a2)*c2*144;cpp_int p1=4*cpp_int(a)*b*(E0-288*c2);cpp_int p2=2*E0*E2+4*cpp_int(a2)*b2-4*cpp_int(c2)*(a2+144*b2);cpp_int p3=4*cpp_int(a)*b*(E2-2*c2);cpp_int p4=E2*E2-4*cpp_int(b2)*c2;p0+=46440*p4;cpp_int A=p0*p0+46440*(p2*p2-2*p1*p3), B=2*p0*p2-p1*p1-46440*p3*p3;cpp_int Q=A*A-46440*B*B; count++;if(!Q)continue;int sign=Q<0?-1:1;if(sign<0)Q=-Q;vector<int> ex;for(int p:P){int e=0;while(Q%p==0){Q/=p;e++;}ex.push_back(e);}if(Q!=1)continue;smooth++;int mask=sign;for(int j=0;j<6;j++)if(ex[j]%2)mask*=P[j];cout<<a<<' '<<b<<' '<<c<<' '<<d<<" ex ";for(int e:ex)cout<<e<<',';cout<<" class "<<mask<<endl;}}cerr<<"tested "<<count<<", smooth "<<smooth<<endl;}
