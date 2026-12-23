#!/usr/bin/env python3
"""Exact BN positive residual, native strict change and fresh lower-edge controls."""
from fractions import Fraction as Q
from itertools import product

b=Q(1,48000)
eps=b/1000
mu=Q(9,10**13)/256000*(b/500)**2
s=mu/100
assert 0<s<b/1000
assert Q(16,5)*s<mu/2
assert Q(19,20)-Q(1,3)>Q(3,5)
assert (eps+b/2)/3<b/5
# Exact extremes of the compensated derivative ranges for any N>=20.
d_lo=3*Q(19,20)-(Q(1,2)+2*b)
d_hi=3-(Q(1,2)-2*b)
assert (Q(1,3)-2*b)/d_hi>Q(1,8)
assert (Q(1,3)+2*b)/d_lo<Q(1,6)
assert (Q(2,3)-2*b)/d_hi>Q(1,4)
assert (Q(2,3)+2*b)/d_lo<Q(1,3)
assert 2*s>5*s/4 and 12*b/25>5*s/4
margins=0
for N,a,t,u in product((20,23,100,10_000),(-eps,eps),(-b/2,b/2),(-s/4,0,s/4)):
    # Exact residual cancellation across rational displacement probes:
    # full mean change is (1-1/N) times t2 level change by the balance.
    dt2=a*Q(1,7)+t*Q(4,15)
    dalpha=(1-Q(1,N))*dt2
    assert s+u+N*dalpha-(N-1)*dt2==s+u
    assert 0<3*s/4<=s+u<=5*s/4
    flo=(N*Q(78,100)-s)/(N-1)-Q(7,10)-s/(4*(N-1))
    assert flo>0
    margins+=1
print(f"{margins} exact length-dependent compensation, positive residual, and primitive trim margins passed")

R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sc(k,x): return tuple(k*a for a in x)
def dot(x): return sum(a*a for a in x)
def flat(x): return sum(x,())
def plus(x,y): return tuple(add(a,b) for a,b in zip(x,y))
def mul(k,x): return tuple(sc(k,a) for a in x)
def out(v):
    return tuple(tuple(sum(R[k][i]*v[k][j] for k in range(6))
                 for j in range(len(v[0]))) for i in range(3))
def rank(A,p):
    A=[list(a) for a in A]
    if not A: return 0
    n,m=len(A),len(A[0])
    r=0
    for j in range(m):
        k=next((k for k in range(r,n) if A[k][j]%p),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k]
        inv=pow(A[r][j]%p,-1,p)
        A[r]=[t*inv%p for t in A[r]]
        for k in range(r+1,n):
            v=A[k][j]%p
            A[k]=[(x-v*y)%p for x,y in zip(A[k],A[r])]
        r+=1
        if r==n:break
    return r
trimcases=0
for a,b0,c,d,e in product(range(-1,2),repeat=5):
    A=((a,b0,c),(c,d,e))
    assert rank(A,3)-rank(((b0,c),(d,e)),3)<=1
    trimcases+=1
print(f"{trimcases} depth-one primitive-subsource rank-contraction controls passed")

zero=(0,)*6
tuples=0
caps=0
for k,m in product(range(-5,6),repeat=2):
    # Native U1⊕U3 counting control: terminal source in U2 is (-u,u);
    # earlier sweep keeps the second U3 coordinate in the true S1/S3 frame.
    u=(k,m,1)
    z=sc(-1,u)+u
    p0=sc(-1,u)+(k,0,0)
    p1=sc(-1,u)+(k,m,0)
    j=add(p1,sc(-1,p0))
    def C(p): return sc(-3,p),add(z,sc(-1,p)),sc(6,p),zero,sc(-2,p),sc(3,z)
    C0,C1=C(p0),C(p1)
    D=zero,zero,zero,zero,z,zero
    H=sc(-3,j),sc(-1,j),sc(6,j),zero,sc(-2,j),zero
    hybrid=sc(-3,p0),add(z,sc(-1,p1)),sc(6,p1),zero,sc(-2,p1),sc(3,z)
    assert out(C0)==out(C1)==out(D)==(z,zero,sc(3,z))
    assert plus(C1,mul(-1,C0))==H and out(H)==(zero,zero,zero)
    assert out(hybrid)==(add(z,sc(3,j)),sc(6,j),sc(3,z))
    # Corrected earlier physical receiver in row3 is via Q, not R:
    # on the graph z, Q removes the terminal U2 contribution and R does not.
    def proj(v):
        return v[0][-2],v[1][-2],v[2][-2]-m*v[2][-1]
    ell=lambda q: -3*q[0]+2*q[1]+q[2]
    assert proj(out(C0))==(m,0,0) and ell(proj(out(C0)))==-3*m
    assert ell(proj(out(hybrid)))==0
    assert (C0[1][-2],C1[1][-2],H[1][-2])==(m,0,-m)
    assert dot(flat(H))==50*dot(j)
    for p,h in product((2,3,7),range(1,4)):
        mod=p**h
        for scalar in range(mod):
            expected=(3*m*scalar)%mod==0
            extra=tuple((scalar*(x-y))%mod for a,bv in zip(out(hybrid),out(C1)) for x,y in zip(a,bv))
            assert (not any(extra))==expected
            assert (ell(proj(out(C0)))*scalar)%mod==(-3*m*scalar)%mod
            caps+=1
    tuples+=1
print(f"{tuples} exact native forced-change / corrected hybrid controls and {caps} fresh depth cases passed")
