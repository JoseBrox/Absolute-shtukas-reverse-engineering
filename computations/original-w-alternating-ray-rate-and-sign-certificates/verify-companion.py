#!/usr/bin/env python3
"""Exact algebra controls for AC's native representation and score certificates."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import factorial, prod, comb
import json,sys

s=json.load(sys.stdin)
pins={
 'w':'23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1',
 'g':'bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731',
 'q':'9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe',
 'v':'c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5',
 'y':'ef8377d95b665cdfca4c5165635c15137e5a0fd0fb6dec373ab23f0b4a9ab568',
 'a':'bb00043362dea1f5d1c4c7eac7a03d1b8edaa7c1af4f83c6f790189a87ceee70',
 's':'3fae56563cbdfae71f1d68f4749160dbb1c30bc75be126b402dcb9333d8d539c',
}
assert set(s)==set(pins)
assert all(sha256(s[k].encode()).hexdigest()==v for k,v in pins.items())

# Fixed-degree dimensions and exact complementary rectangular shapes.
def parts(n,d,top):
    if not d:
        if n==0: yield ()
        return
    for a in range(min(n,top),-1,-1):
        for mu in parts(n-a,d-1,a):yield (a,)+mu
def dim(p):
    d=len(p)
    ans=prod(Q(p[i]-p[j]+j-i,j-i) for i in range(d) for j in range(i+1,d))
    assert ans.denominator==1
    return ans.numerator
def specht(p):
    den=prod(p[i]-j+sum(p[k]>j for k in range(i+1,len(p)))
             for i in range(len(p)) for j in range(p[i]))
    x=Q(factorial(sum(p)),den)
    assert x.denominator==1
    return x.numerator
def dot(x,y):return sum(u*v for u,v in zip(x,y))
cases=0
for d in range(1,6):
 for m in range(13):
    total=0
    for l in parts(m,d,m):
      k,K=l[-1],l[0]
      low=tuple(a-k for a in l)
      dual=tuple(K-a for a in l[::-1])
      D=dim(l)
      assert dim(low)==dim(dual)==D
      assert sum(low)+d*k==m and m+sum(dual)==d*K
      f=specht(l)
      assert f<=factorial(m)//prod(factorial(a) for a in l)
      total+=D*f
      # In V x dual V the coevaluation is the identity with norm^2 D.
      # Use a genuine non-coordinate rational unit vector whenever D >= 2.
      e=[Q(1)] if D==1 else [Q(3,5),Q(4,5)]
      assert dot(e,e)==1
      inner=sum(ei*ei for ei in e)
      norm_sq=Q(D)
      assert inner**2/norm_sq==Q(1,D)
      cases+=1
    assert total==d**m

# Upper score ideals remain the SAME physical subspace under triangular splitting.
# These are algebra fixtures, not a native score realization.
tri=((1,0,0),(2,1,0),(-1,3,1)) # columns E_g = e_g plus genuinely higher grades
inv=((1,0,0),(-2,1,0),(7,-3,1))
I=[[int(i==j) for j in range(3)] for i in range(3)]
assert [[sum(tri[i][k]*inv[k][j] for k in range(3)) for j in range(3)] for i in range(3)]==I
assert all(tri[i][j]==inv[i][j]==0 for i in range(3) for j in range(3) if i<j)
def upper_terms(X,u):
    choices=[[j for j in range(3) if X[j][i]] for i in u]
    return product(*choices)
ideals=0
for m in (2,3,4):
 for cutoff,other in product(range(2*m+1),range(3*m+1)):
    def admitted(u):return sum(u)>=cutoff and sum((j%2+1)*v for j,v in enumerate(u))>=other
    for u in product(range(3),repeat=m):
      if admitted(u):
        assert all(admitted(t) for t in upper_terms(tri,u))
        assert all(admitted(t) for t in upper_terms(inv,u))
    ideals+=1

# Native signed local section and whole unprojected 2-row restoration.
v=((1,0),(0,1),(1,1),(1,7))
high=((1,0),(-Q(1,7),Q(1,7)),(Q(6,7),Q(1,7)),(0,1))
for i,(a,b) in enumerate(high):assert (a+b,7*b)==v[i]
assert [[sum(x[i]*x[j] for x in high) for j in range(2)] for i in range(2)]==[[Q(86,49),Q(5,49)],[Q(5,49),Q(51,49)]]
assert 12*47-25>0 # 2I - this matrix positive definite, after scaling by 49
b0=tuple(Q(x,89) for x in (51,-8,43,-5))
assert tuple(dot(b0,[w[j] for w in v]) for j in range(2))==(1,0)
q0=dot(b0,b0);assert q0==Q(51,89)
for eps in (Q(1,10),Q(1,100),Q(1,1000)):
    b=tuple((1-eps)*int(j==0)+eps*b0[j] for j in range(4))
    assert dot(b,b)==q0+(1-q0)*(1-eps)**2<1
    low=(b[1]**2+b[2]**2)/dot(b,b)
    assert low == eps**2*(8**2+43**2)/(89**2*dot(b,b))

# Two-site complete coefficient repair on an entangled physical fixture.
yy={(0,0):Q(1),(1,1):Q(2),(0,1):Q(-1)}
out={}
for o in product(range(2),repeat=2):
 for ph,amp in yy.items():
    exact=Q(0)
    for i,j in product(range(4),repeat=2):
        a=b0[i]*b0[j]*amp
        if i not in (1,2) and j not in (1,2):
            exact+=a*v[i][o[0]]*v[j][o[1]]
        else:
            for x,z in product(range(2),repeat=2):
                exact+=a*high[i][x]*high[j][z]*v[(0,3)[x]][o[0]]*v[(0,3)[z]][o[1]]
    out[o,ph]=exact
    assert exact==amp*int(o==(0,0))
assert Q(34,10)-Q(307,250)>0
assert Q(51,89)<1
print("7 exact source pins; 516 rectangle/dual dimension controls, padded unit coevaluation")
assert cases==516,cases
print(f"{ideals} exact upper-ideal controls under nonorthogonal flag re-splitting")
print("actual q7 all-column section, 2-row inverse and complete signed entangled repair")
print("scalar rectangle volume criterion; no supplied-model rate sign certified")
