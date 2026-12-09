from itertools import product
U=(-1,2,3,5,7,17,43); P=(2,3,5,7,17,43,0); l=1290; mu=25585

def vp(a,p):
 v=0
 while a%p==0:a//=p;v+=1
 return v,a

def leg(a,p):return int(pow(a%p,(p-1)//2,p)==p-1)
def hilbert(a,b,p):
 if p==0:return int(a<0 and b<0)
 u,a=vp(a,p);v,b=vp(b,p)
 if p==2:return (((a-1)//2)*((b-1)//2)+u*((b*b-1)//8)+v*((a*a-1)//8))%2
 return (u*v*((p-1)//2)+v*leg(a,p)+u*leg(b,p))%2

def bits(a,b):return sum(hilbert(a,b,p)<<i for i,p in enumerate(P))
def first(a,j):
 if j%2:return 0
 t=bits(-1,a)<<(7*j)
 if j>0:t^=bits(l,a)<<(7*(j-1))
 if j<4:t^=bits(mu,a)<<(7*(j+1))
 return t
# variables d1,d3,w0,...,w4 (7 bits each), and 35 equations.
columns=[bits(mu,a)*((1<<14)+(1<<21)) for a in U]+[bits(l,a)*((1<<7)+(1<<14)) for a in U]+[first(a,j) for j in range(5) for a in U]
rows=[sum(((c>>j)&1)<<i for i,c in enumerate(columns)) for j in range(35)]

def echelon(rows):
 basis={}
 for r in rows:
  while r:
   i=r.bit_length()-1
   if i in basis:r^=basis[i]
   else:basis[i]=r;break
 return basis

def reduce(x,basis):
 for i in sorted(basis,reverse=True):
  if x>>i&1:x^=basis[i]
 return x

def mask(a):
 r=int(a<0);a=abs(a)
 for i,p in enumerate(U[1:],1):
  while a%p==0:a//=p;r^=1<<i
 assert a==1
 return r

def sign(s,a):return (s&mask(a)).bit_count()%2

mixed=[]
for j in range(32):
 sig=1|(j<<2) # chi_-1=1, chi_2=0
 u=sign(sig,mu);v=sign(sig,l)
 # f/2 modulo 2
 row=(sig if u else 0)|((sig if v else 0)<<7)|((sig if u else 0)<<14)|(sig<<28)|((sig if v else 0)<<42)
 mixed.append(row)
print('Hilbert rank',len(echelon(rows)))
B=echelon(rows+mixed);print('joint rank',len(B))
b=(1<<(14+3))|(1<<(42+3))
print('b forced?',reduce(b,B)==0,'remainder',hex(reduce(b,B)))
# print a minimal subset of signatures for the target if possible
if reduce(b,B)==0:
 ids=list(range(32))
 for j in range(32):
  a=[i for i in ids if i!=j]
  if reduce(b,echelon(rows+[mixed[i] for i in a]))==0:ids=a
 print('sufficient signatures',[(j,1|j<<2) for j in ids])
