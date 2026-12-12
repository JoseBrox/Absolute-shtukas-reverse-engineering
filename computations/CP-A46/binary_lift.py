"""A246: explicit twisted mixed-lattice lift, followed by three norm cups.
The checked object is the original case-3 primal projection of A210, not a
full T/64 cocycle. The arithmetic norm signs are specified in the proof.
"""
from mixed import *
from collections import deque
from math import gcd
from cups import hil,PS
M=32
st=np.array([2,8,8,1,1,1]);NN=np.array([4,32,32,64,16]);I=(1,0,0,1)
G=[(1,0,2,1),(31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)]
orders=[16,2,8,8,16];e=np.array([0,0,0,32,0]);half=e//2
Z=np.zeros(6,dtype=np.int64);zero=np.zeros(5,dtype=np.int64)
# Characters of 2,lambda,mu,3,7 are read from k mod2.
def J(k,l):return int((k[0]*(l[1]+l[2])+k[1]*(l[3]+l[5]))%2)
def mul(X,Y):
 g,k,x=X;h,l,y=Y
 return mm(g,h,M),(k+det(g,M)*l)%M,(x+rho(g,64)@y+e*J(k,l))%NN
one=(I,Z,zero)
def eq(X,Y):assert X[0]==Y[0] and np.array_equal(X[1],Y[1]) and np.array_equal(X[2],Y[2]),(X,Y)
# Verify stable scaled quotient and action of kernel of mod32 to mod128.
Q=NN//P
assert np.all(AV%P[None,:]==0) and np.all(BV%P[None,:]==0)
# Check the arithmetic group conditions on each generator of congruence kernel.
for h in ((33,0,0,1),(1,32,0,1),(1,0,32,1),(1,0,0,33)):
 A=rho(h,128)*P[None,:];assert np.all(A%P[:,None]==0)
 assert np.all((A//P[:,None]-np.eye(5,dtype=np.int64))%Q[:,None]==0)
# Fixed central scalar multiples 16m3 and their actual order in Q64.
for g in G:
 A=rho(g,128)*P[None,:];assert np.all(A%P[:,None]==0)
 assert np.all(((A//P[:,None])*Q[None,:])%Q[:,None]==0)
 assert np.array_equal((rho(g,64)@half)%NN,half)
assert np.any(e%NN) and not np.any(2*e%NN)
# Translation generator lifts: 32m3 added to first three only.
tt=[]
for j in range(6):
 k=Z.copy();k[j]=st[j]
 h=(I,k,(beta(I,k)+(e if j<3 else zero))%NN)
 a=[one]
 for _ in range(M//st[j]):a.append(mul(a[-1],h))
 eq(a[-1],one);tt.append(a)
def trans(k):
 k=k%M;assert np.all(k%st==0)
 X=one
 for j,s in enumerate(k//st):X=mul(X,tt[j][int(s)])
 return X
for i in range(6):
 for j in range(6):eq(mul(tt[i][1],tt[j][1]),mul(tt[j][1],tt[i][1]))
pw=[]
for j,g in enumerate(G):
 k=step_eps(g,3);h=(g,k,(beta(g,k)+(e if j==0 else zero))%NN)
 a=[one]
 for _ in range(orders[j]):a.append(mul(a[-1],h))
 pw.append(a)
for i in range(6):
 for j,g in enumerate(G):eq(mul(pw[j][1],tt[i][1]),mul(trans(det(g,M)*tt[i][1][1]),pw[j][1]))
logs={pow(5,i,M):i for i in range(8)}
@lru_cache(None)
def normal(g):
 a,b,c,d=g;ai=pow(a,-1,M);s=int(a%4==3);i=c*ai%M//2;j=b*ai%M//2;u=logs[(-a if s else a)%M];v=logs[det(g,M)*ai%M]
 X=one
 for j,l in enumerate([i,s,u,v,j]):X=mul(X,pw[j][l])
 assert X[0]==g
 return X

def value(g,k):
 X=normal(g);return mul(trans(k-X[1]),X)
# Exact right-generator law proves the full section recurrence. Translation
# law and section/translation conjugation complete it on the overgroup.
GS=[g for g in product(range(32),repeat=4) if g[0]%2 and g[1]%2==g[2]%2==0 and g[3]%4==1]
moduli=np.array([2,8,8,1,1,1])
for g in GS:
 X=normal(g)
 assert np.all((X[1]-step_eps(g,3))%moduli==0)
 assert np.all((X[2]-beta(g,X[1]))%np.array([4,32,32,32,16])==0)
 for j in range(5):
  Y=mul(X,pw[j][1]);eq(Y,value(Y[0],Y[1]))
  assert np.all((step_eps(Y[0],3)-Y[1])%moduli==0)
print('mixed binary lift section edges',len(GS)*5,flush=True)
# Verify exact equality of ordered cup tensors with norm identities.
primes=[-1,2,3,5,7,17,43]
def mask(a):return sum((int(a<0) if p==-1 else int(a%p==0))<<i for i,p in enumerate(primes))
def cup(a,b):return sum(1<<(7*i+j) for i in range(7) for j in range(7) if mask(a)>>i&1 and mask(b)>>j&1)
Jt=cup(2,1290)^cup(2,25585)^cup(1290,3)^cup(1290,7)
norms=[(2,2,2,1,1),(2,17,5,2,1),(645,21,27,1,2)]
for a,b,x,y,z in norms:assert x*x-a*y*y==b*z*z;Jt^=cup(a,b)
assert Jt==0
assert all(hil(2,1290,p)^hil(2,25585,p)^hil(1290,3,p)^hil(1290,7,p)==0 for p in PS)
print('three norm identities and all seven local Hilbert sums verified')
print('actual binary primitive gives lift of unchanged beta projection; no order-four primitive asserted')
