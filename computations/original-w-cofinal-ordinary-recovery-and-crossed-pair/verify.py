from fractions import Fraction as Q
from itertools import product
from math import gcd,lcm
from random import Random

def logp(n,p):
    k=0
    while n%p==0:n//=p;k+=1
    assert n==1;return k
def add(x,y,M):
    return tuple((a+b)%M for a,b in zip(x,y))
def lin(r,z):
    return sum(a*b for a,b in zip(r,z))

rng=Random(2705)
nc=nloss=ncredit=nsubrail=0
for p,j,k in product((2,3,5),(1,2,3),(0,1,2)):
    M=p**(j+k); m=p**j
    if M>81:continue
    V=tuple(product(range(M),repeat=2))
    for trial in range(12):
        # A true ordinary map from a primitive two-coordinate module
        # to one free and two torsion coordinates. The masks below are
        # ambient reductions, not reduction of a separate raw kernel.
        rows=tuple((rng.randint(-7,7),rng.randint(-7,7) if trial%3 else 0) for _ in range(3))
        ex=(None,1+trial%3,trial%4)
        def U(s):
            q=tuple(p**(s if t is None else min(s,t)) for t in ex)
            return {v for v in V if all(lin(r,v)%d==0 for r,d in zip(rows,q))}
        U0=U(j); U1=U(j+k); pku={tuple(p**k*a%M for a in v) for v in U0}
        assert pku<=U1<=U0
        assert len(U0)==p**(2*k)*len(pku)
        neutral={ (0,p**(trial%2)*b%M) for b in range(M)} if trial%3==0 else {(0,0)}
        assert neutral<=U1
        Kk={tuple(a%(p**k) for a in z) for z in neutral}
        T={add(x,y,M) for x in pku for y in neutral}
        assert len(T)%len(pku)==0 and len(T)//len(pku)>=len(Kk)
        A0={tuple(a%m for a in v) for v in U0}
        A1={tuple(a%m for a in v) for v in U1}
        base={tuple(a%m for a in v) for v in neutral}
        marker=tuple(rng.randrange(m) for _ in range(2))
        F={add(x,tuple(marker[a]*l for a in range(2)),m) for x in base for l in range(m)}
        H0={add(x,y,m) for x in A0 for y in F}
        H1={add(x,y,m) for x in A1 for y in F}
        assert H1<=H0 and len(H0)%len(H1)==0
        e0=logp(len(H0)//len(F),p); e1=logp(len(H1)//len(F),p)
        cap=2*k-logp(len(Kk),p)
        assert 0<=e0-e1<=logp(len(U0)//len(T),p)<=cap
        nc+=1;nloss+=e0>e1;ncredit+=len(Kk)>1;nsubrail+=e0-e1<2*k

nge=0
for m,L in product(range(2,34),range(1,7)):
    N=1+lcm(*range(1,L+1))
    # Divide the literal lambda increment by delta/4; translation by
    # the fixed level and entire true residual does not affect length.
    cells={}
    for i in range(1,N-1):
        s=Q(i,N-1)
        g=(s.numerator*(m-1)+s.denominator-1)//s.denominator
        x=Q(g,m-1)
        # Exact right successor; no left value of omega is charged.
        assert Q(g-1,m-1)<s<=x
        if x>s:cells[g]=(min(s,cells.get(g,(s,x))[0]),x)
    iv=[cells[g] for g in sorted(cells)]
    assert all(0<=a<b<=1 and b-a<Q(1,m-1) for a,b in iv)
    assert all(iv[i][1]<=iv[i+1][0] for i in range(len(iv)-1))
    assert sum(b-a for a,b in iv)<=min(Q(1),Q(N-2,m-1))
    nge+=1

nflags=0
for p,j,n,k in product((2,3,5),range(1,7),range(1,9),range(0,5)):
    # The p^n full-rank ordinary line gives primitive gap without
    # carry: its finite test has the typed quotient H/p^n H.
    for J in (j,j+k):
        assert min(j,min(n,J))==min(j,n)
    idx=min(j,n); length=j-idx
    if n>=j:assert length==0 and idx==j
    nflags+=1

print(f"{nc} exact marked endpoint quotient controls; {nloss} strict read losses and {ncredit} nontrivial ambient neutral credits")
print(f"{nge} literal cofinal right-successor grid controls; {nflags} primitive-meet versus carry arithmetic checks")
from fractions import Fraction as Q
def det(A):
 A=[list(map(Q,r)) for r in A];o=1
 for i in range(len(A)):
  k=next((k for k in range(i,len(A)) if A[k][i]),None)
  if k is None:return Q(0)
  if k!=i:A[k],A[i]=A[i],A[k];o=-o
  p=A[i][i];o*=p
  for j in range(i+1,len(A)):
   a=A[j][i]/p;A[j]=[x-a*y for x,y in zip(A[j],A[i])]
 return o
K=[[3,0,1,0,0],[0,3,-1,1,1],[1,-1,5,-1,-1],[0,1,-1,3,1],[0,1,-1,1,2]]
v=[1,0,1,0,0]
assert det(K)==144 and det([[x-v[i]*v[j] for j,x in enumerate(r)] for i,r in enumerate(K)])==80
nguard=0
for b in (0,1,2,3,5,11,26):
    rows=[(1,-1,0,0,0,0,0),(0,0,1,-1,0,0,0),
          (1,0,-1,0,-1,-1,0),(0,0,1,0,0,0,-1),(0,0,1,0,0,0,0)]
    rows=[a+(0,)*b for a in rows]
    rows.extend(tuple((i==0)-(i==7+j) for i in range(7+b)) for j in range(b))
    gram=[[int(i==j)+sum(a*c for a,c in zip(x,y)) for j,y in enumerate(rows)] for i,x in enumerate(rows)]
    assert det(gram)==2**b*(144+40*b)
    nguard+=1

# In the ordered true earlier frame use its exact Boolean grade model.
# The H cap matters if the upper H level reverses outside held support.
nreverse=0
ambient=set(range(-5,6))
for a,bH,bB in product(range(-4,5),repeat=3):
    if bB<=a:continue
    B={x for x in ambient if a<x<=bB}
    H={x for x in ambient if a<x<=bH}
    comp={x for x in ambient if x<=a or x>bH}
    assert (B&H).isdisjoint(comp)
    nreverse+=bH<a and bool(B&comp)
assert nreverse>0
print(f"{nguard} exact enlarged signed determinants; {nreverse} outside reversed-H guards")
print("No native W transition value, limiting gap or real form is evaluated.")
