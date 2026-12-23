#!/usr/bin/env python3
"""Exact 3-local joint ambient clock for the AP27W middle-only pair."""
from fractions import Fraction as F
from collections import Counter
from itertools import permutations
from math import lcm

E1=(1,0,0); E2=(0,1,0); E3=(0,0,1)
B1=(1,2,0); B2=(1,1,1); B3=(1,0,3)
ZERO=(0,0); BOTH=(1,1); ONE=(1,0); TWO=(0,1)
def determinant(cols):
    return sum((-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
               *cols[0][p[0]]*cols[1][p[1]]*cols[2][p[2]]
               for p in permutations(range(3)))
def vp(n):
    if n==0: return float('inf')
    n=F(n); a,b=abs(n.numerator),n.denominator; v=0
    while a%3==0: a//=3; v+=1
    while b%3==0: b//=3; v-=1
    return v
def paid(triple,i,j):
    return tuple(tuple(3**(i if c==E1 else j if c==B3 else 0)*x for x in c)
                 for c in triple)
def coordinates(A,v):
    d=determinant(A)
    return tuple(F(determinant(A[:k]+(v,)+A[k+1:]),d) for k in range(3))
def check(A,cols,exps):
    assert vp(determinant(A))==0
    C=tuple(coordinates(A,c) for c in cols)
    assert all(vp(C[j][i])>=exps[i] for j in range(3) for i in range(3))
    assert vp(determinant(cols))==sum(exps)
    assert tuple(min(vp(c[i]) for c in C) for i in range(3))==exps

def unchanged_middle(t,old,new):
    first=B3 if new==ONE else E1; chart=(first,t,E3)
    exp={ZERO:(0,0,1),BOTH:(1,0,2),ONE:(0,0,2),TWO:(0,0,2)}
    assert new in exp and old in exp
    return chart,exp[old],exp[new]
def switched(old,new):
    if (old,new) in {(ZERO,ZERO),(BOTH,BOTH),(TWO,TWO)}:
        A=(E1,E2,B2)
    else:
        A=(B3,E2,B2)
    exp={ (ZERO,ZERO): ((0,0,1),(0,1,0)),
          (BOTH,BOTH): ((1,0,2),(1,2,0)),
          (BOTH,ONE):  ((1,0,2),(0,2,0)),
          (ZERO,ONE):  ((0,0,1),(0,2,0)),
          (ONE,ONE):   ((0,0,2),(0,2,0)),
          (TWO,TWO):   ((0,0,2),(0,2,0)) }
    return A,*exp[old,new]

def data(u):
    ell=40*u/(31+36*u); k=16*u/(31+36*u); d=F(1,60); w=F(13,20)
    left=[(ZERO,ZERO,2-w-2*d-ell),(BOTH,BOTH,w-k),(BOTH,ONE,k),
          (ZERO,ONE,ell),(ONE,ONE,d),(TWO,TWO,d)]
    A0=(B1,B2,B3); A1=(E1,B2,B3); A2=(E1,E2,B3); A3=(E1,E2,E3)
    bands=[('top',A0,A0,F(2,3)),('upper',A1,A1,F(1,12)),
           ('swept',A2,A1,u),('lower',A2,A2,F(1,12)-u),
           ('bottom',A3,A3,F(1,6))]
    m=Counter(); checks=0
    for name,P,Q,r in bands:
        for i,j,w0 in left:
            if name=='swept':
                A,z,zp=switched(i,j)
            elif name in ('upper','lower'):
                A,z,zp=unchanged_middle(P[1],i,j)
            else:
                A=P
                ep=lambda b:tuple(b[0] if c==E1 else b[1] if c==B3 else 0 for c in A)
                z,zp=ep(i),ep(j)
            check(A,paid(P,*i),z); check(A,paid(Q,*j),zp)
            for x,y in zip(z,zp): m[x,y]+=r*w0/6
            checks+=1
    assert sum(m.values())==1 and all(v>=0 for v in m.values())
    assert sum(x*v for (x,y),v in m.items())==sum(y*v for (x,y),v in m.items())==F(5,27)
    return m,checks

def convolve(A,B):
    C=Counter()
    for (i,j),v in A.items():
        for (x,y),w in B.items(): C[i+x,j+y]+=v*w
    return C

u=F(1,48000)
m,checks=data(u); assert checks==30
mu=F(5,27)
var0=sum((x-mu)**2*v for (x,y),v in m.items())
var1=sum((y-mu)**2*v for (x,y),v in m.items())
varD=sum((y-x)**2*v for (x,y),v in m.items())
cov=sum((x-mu)*(y-mu)*v for (x,y),v in m.items())
assert varD==F(33332929,1071385920000) and varD==var0+var1-2*cov
assert var0*var1>cov*cov and m[0,0]*m[0,1]*m[1,0]>0
den=lcm(*(x.denominator for x in m.values()))
weights={ij:int(den*v) for ij,v in m.items() if v}
print(f'{checks} paired cells: all basis units, scaled row ideals and ordinary indices verified.')
print('joint law numerator /',den)
for i in range(3): print(tuple(weights.get((i,j),0) for j in range(3)))
print('moments:',var0,var1,varD,cov)
print('one-slot ambient normalized strict meet caps h=1,2:',
      tuple(sum(v*min(h,max(i,j)) for (i,j),v in m.items()) for h in (1,2)))
T=Counter({(0,0):1})
for N in range(1,9):
    T=convolve(T,weights)
    assert sum(T.values())==den**N
    f=lambda h:F(sum(w*min(h,max(i,j)) for (i,j),w in T.items()),den**N)
    own0=lambda h:F(sum(w*min(h,i) for (i,j),w in T.items()),den**N)
    own1=lambda h:F(sum(w*min(h,j) for (i,j),w in T.items()),den**N)
    # Exact late compatibility with the known centered relative clock formula.
    d=F(sum(w*abs(j-i) for (i,j),w in T.items()),2*den**N)
    assert f(2*N)==N*mu+d
    assert all(f(h)>=max(own0(h),own1(h)) for h in range(2*N+1))
    # ordinary intersection from exponents first; its reduction agrees with
    # reducing both and then intersecting *in this proved common local basis*.
    for h in range(2*N+1):
        assert all(min(h,max(i,j))==max(min(h,i),min(h,j)) for i,j in T)
    if N in (1,2,4): print('N,h=1,late:',N,f(1),f(2*N))
print('exact joint tensor cap recurrence through N=8.')
