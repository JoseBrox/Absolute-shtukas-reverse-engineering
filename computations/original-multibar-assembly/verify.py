#!/usr/bin/env python3
"""Exact finite algebra controls for AP27CO. Native AV rank is proved separately."""
from itertools import product
from random import Random
from fractions import Fraction as Q
from sympy import Matrix, zeros, eye

rng=Random(270325)
def sel(n,ids):
    return Matrix.diag(*(int(i in ids) for i in range(n)))
def hs(M): return sum(x*x for x in M)
def bd(r,X,Y,t):
    return Matrix.vstack(Matrix.hstack(r,X),Matrix.hstack(Y,t))
def bits(n):
    return frozenset(i for i in range(n) if rng.randrange(2))
ct=st=raw=0
for r,t in ((2,2),(3,4),(5,4),(4,6)):
    X=Matrix(r,t,[rng.randrange(-5,6) for _ in range(r*t)])
    R,T=frozenset(range(r)),frozenset(range(t))
    def P(s,u):return bd(sel(r,s),sel(r,s)*X*sel(t,T-u),zeros(t,r),sel(t,u))
    def C(s,u):return bd(sel(r,s),zeros(r,t),zeros(t,r),sel(t,u))
    V=bd(3*eye(r),zeros(r,t),zeros(t,r),eye(t))
    for it in range(28):
        s,u,p,v=bits(r),bits(t),bits(r),bits(t)
        A,B=P(s,u),P(p,v)
        assert A*A==A and C(s,u)**2==C(s,u)
        assert C(s,u)*C(p,v)==C(s&p,u&v)
        assert A*B-P(s&p,u&v)==bd(zeros(r),sel(r,s-p)*X*sel(t,v-u),zeros(t,r),zeros(t))
        ct+=1
        Y=A*V; W=C(s,u)*V
        assert Y[:r,r:]==sel(r,s)*X*sel(t,T-u)
        assert all(int(x)%3==0 for x in W[:r,:])
        assert all(int(Y[i,j])%3==0 for i in range(r) for j in range(r+t))==all(
            int(x)%3==0 for x in sel(r,s)*X*sel(t,T-u))
        raw+=1
        ns=[(bits(r),bits(t)) for _ in range(2+r*it%13)]
        S=R.intersection(*(a for a,b in ns)); U=T.intersection(*(b for a,b in ns))
        Prod=eye(r+t)
        for a,b in ns: Prod=Prod*P(a,b)
        D=zeros(r,t)
        for j in T-U:
            q=max(k for k,(a,b) in enumerate(ns) if j not in b)
            mask=R.intersection(*(a for a,b in ns[:q+1]))
            D[:,j]=sel(r,mask)*X[:,j]
        assert Prod==bd(sel(r,S),D,zeros(t,r),sel(t,U))
        assert hs(D)<=hs(X) and hs(D-P(S,U)[:r,r:])<=hs(X)
        st+=1
# Exact scalar controls for the same native 2+2 tolerance obstruction,
# using rational row-vector coefficients in the invariant 3-plane.
lam=Q(3,4); m2=Q(6,5)
def E2(c,i):return 1+(lam-c[i])**2/(1-sum(x*x for x in c))
def F2(c):return 1/(1-sum(x*x for x in c))
assert E2([Q(1,2),Q(1,2)],0)==Q(9,8)<m2
assert E2([Q(3,8),Q(0)],0)==F2([Q(3,8),Q(0)])==Q(64,55)<m2
assert Q(101,100)**2*Q(64,55)<m2
assert (Q(3,2)+Q(1,50))**2/2<m2
# ((1+1/sqrt(2))/sqrt(6))^2 = (3/2+sqrt(2))/6 < (3/4)^2
assert Q(2)<(6*lam**2-Q(3,2))**2 and 6*lam**2-Q(3,2)>0
print("Exact overlap-selector/composition tests:",ct)
print("Actual paid-lattice spill and corrected selector controls:",raw)
print("Ordered products checked against first lost late-axis formula:",st)
print("Exact 2+2 pairwise-feasible/joint-infeasible tolerance inequalities: OK")
