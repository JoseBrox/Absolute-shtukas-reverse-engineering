// Bounded norm-form search. No assertion about all S-units.
#include <boost/multiprecision/cpp_int.hpp>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;using boost::multiprecision::cpp_int;
int main(int argc,char**argv){long L=argc>1?atol(argv[1]):40;long count=0,smooth=0;vector<int>P={2,3,5,7,17,43};for(long c=1;c<=L;c++)for(long d=1;d<=L;d++)for(long a=1;a<=L*2;a++){if(gcd(gcd(c,d),a)>1)continue;for(long b:{c+d,c-d}){if(!b)continue; long a2=a*a,b2=b*b,c2=c*c,d2=d*d;cpp_int p0=cpp_int(a2+c2+d2)*(a2+c2+d2)-4*cpp_int(a2)*c2; cpp_int p1=4*cpp_int(a)*b*(a2-c2+d2); cpp_int p2=2*cpp_int(a2+c2+d2)*(b2+c2-d2)+4*cpp_int(a2)*b2-4*cpp_int(c2)*(a2+b2);cpp_int p3=4*cpp_int(a)*b*(b2-c2-d2);cpp_int A=215*p0*p0+96*(p2*p2-2*p1*p3), B=215*(2*p0*p2-p1*p1)-96*p3*p3;cpp_int Q=215*A*A-96*B*B; count++;if(!Q)continue;int sign=Q<0?-1:1;if(sign<0)Q=-Q;vector<int> ex;for(int p:P){int e=0;while(Q%p==0){Q/=p;e++;}ex.push_back(e-(p==5||p==43?3:0));}if(Q!=1)continue;smooth++;int mask=sign;for(int j=0;j<6;j++)if(ex[j]%2)mask*=P[j];cout<<a<<' '<<b<<' '<<c<<' '<<d<<" ex ";for(int e:ex)cout<<e<<',';cout<<" class "<<mask<<endl;}}cerr<<"tested "<<count<<", smooth "<<smooth<<endl;}
