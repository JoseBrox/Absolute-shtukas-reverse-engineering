from fractions import Fraction
from math import comb

def primes(n):return [p for p in range(2,n+1) if all(p%d for d in range(2,int(p**.5)+1))]
def Bwindow(p,n,r):
 C={}
 for j in range(r,-1,-1):
  N=n-j;M=p**(r+1-j);z=sum(pow(a,N,M) for a in range(p))%M
  for i in range(1,r-j+1):z-=comb(N,i)*p**i*pow(i+1,-1,M)*C[j+i]
  C[j]=z%M
 return C[0]
def interp(p,k,r):
 M=p**r;g=pow(1+p,p-1,M*p);nodes=[pow(g,j,M*p) for j in range(1,r+1)];out=0
 for j in range(r):
  n=(j+1)*(p-1)-k;w=1
  for i in range(r):
   if i!=j:w=w*((1-nodes[i])//p)*pow((nodes[j]-nodes[i])//p,-1,M)%M
  C=Bwindow(p,n,r);assert C%p==0
  out+=w*(1-pow(p,n-1,M))*(C//p)*pow(n,-1,M)
 return out%M
def bernoulli(n):
 B=[Fraction(1)]
 for j in range(1,n+1):B.append(-sum(comb(j+1,i)*B[i] for i in range(j))/(j+1))
 return B
B=bernoulli(8)
n=0;c=0
for p in primes(97):
 if p<5:continue
 for r in range(1,min(8,p-3)+1):
  m=p**(r+1)
  for k in range(2,p-r,2):
   H=lambda s:sum(pow(a,-s,m) for a in range(1,p))%m
   v=sum((-1)**i*comb(k+i-1,i)*p**i*B[i].numerator*pow(B[i].denominator,-1,m)*H(k+i) for i in range(r+1))%m
   assert v==(-k*p*interp(p,k,r))%m,(p,k,r,v);n+=1
   if r==2 and k+2<p-1:assert v==H(k);c+=1
print('general residue identities',n,'depth-two simplified identities',c)
