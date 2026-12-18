#!/usr/bin/env python3
"""Solver-free exact path payload threshold, using word-coordinate phase and energy prices."""
from itertools import product
from fractions import Fraction as Q
W=list(product((1,-1),repeat=4))
V=list(product(range(4),W))
G=((0,1),(0,2),(1,3))
K=[]; P=[]
for i,j in G:
    for pp in W:
        if pp[i]!=1 or pp[j]!=1: continue
        def flip(S):
            return tuple(-a if i in S else a for i,a in enumerate(pp))
        m1,m2,mm=flip((j,)),flip((i,)),flip((i,j))
        for items in [[(i,m1,1),(i,m2,-1)],[(j,m1,1),(j,m2,-1)],
                      [(i,pp,1),(j,pp,-1),(i,mm,-1),(j,mm,1)]]:
            row=[0]*len(V)
            for h,w,z in items: row[V.index((h,w))]+=z
            K.append(row)
        P.append((m1,m2))
y=[Q(a,5) for a in [4,-4,0]*4+[3,-5,-1]*8]
blocks=[(-8,8,0),(4,4,24),(-4,-4,-24),(8,-8,0),
        (16,-16,12),(0,0,0),(0,0,0),(-16,-16,-12),
        (16,-16,12),(0,0,0),(0,0,0),(-16,-16,-12)]
z=[Q(a,25) for row in blocks for a in row]
u=[Q(a,25) for a in [12]+[0]*14+[12]+[12,12,16,16]]
g=[Q(2,5)*(w[i]+sum(w[j] for j in range(4) if tuple(sorted((i,j))) in G)) for i,w in V]
for j,(i,w) in enumerate(V):
    assert sum(row[j]*v for row,v in zip(K,y))==w[i]-g[j]
    assert u[W.index(w)]+u[16+i]+sum(row[j]*v for row,v in zip(K,z))>=g[j]**2
Gamma=sum(a*b for a,b in zip(u,[Q(1,32)]*16+[Q(3,128)]*4))/4
C2=max(sum(max(abs(t) for t in y[3*j:3*j+3])**2/4 for j,ab in enumerate(P) if w in ab) for w in W)
d=max(sum(max(abs(z[3*j])/2,abs(z[3*j+1])/2,abs(z[3*j+2]))/4 for j,ab in enumerate(P) if w in ab) for w in W)
assert (Gamma,C2,d)==(Q(33,1600),Q(33,50),Q(6,25))
rho=d+Q(45,16)*C2
assert rho==Q(1677,800)
eps0=Q(1,6750)
assert eps0<Q(1,64)
Gmax=Gamma+rho*eps0
M=Q(3,128)
H=4*M+(12-32*M)**2/(4*(15/Gmax-16-64*M))
def logbox(k,n=32):
    x=Q(k-1,k+1);l=2*sum(x**(2*j+1)/Q(2*j+1) for j in range(n))
    return l,l+2*x**(2*n+1)/((2*n+1)*(1-x*x))
l2,h2=logbox(2);l3,h3=logbox(3)
pL=1-Q(3,8)*h3/l2
assert H < 10-4/pL
assert 21528==207*208//2
print("exact path effective phase cap 33/1600 + (1677/800) epsilon")
print("strict infeasibility up to epsilon =",eps0)

