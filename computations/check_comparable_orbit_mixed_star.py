#!/usr/bin/env python3
"""Exact score separation, actual cross rows, and inherited middle/bottom star."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form as snf

# Certified rational bounds on the published physical entropy moments.
assert 2**79 < 3**50 < 2**80 and 2**2807 < 7**1000 < 2**2808
lo4=Q(1,16)+(1-Q(3,8)*Q(80,50))/2
hi4=Q(1,16)+(1-Q(3,8)*Q(79,50))/2
lo5=Q(3,4)-Q(7,32)*Q(2808,1000)
hi5=Q(3,4)-Q(7,32)*Q(2807,1000)
a,b,c,e=Q(13,50),Q(27,100),Q(27,200),Q(137,1000)
assert a<lo4<hi4<b and c<lo5<hi5<e
assert 16*a*(1-b)>Q(1,4) and 16*c*c*(1-b)/b>Q(1,4)
o_lo=64*c*(a-e)/b
o_hi=64*e*(b-c)/a
assert o_lo>(Q(3,2)+2*e)**2 and o_hi<(2+2*c)**2

# Four genuine old matching color rows through the bottom word.
O=(0,0,0,0)
words=[]
for i,j in product((0,1),(2,3)):
    w=tuple(int(k in (i,j)) for k in range(4))
    assert tuple(w[k]^int(k in (i,j)) for k in range(4))==O
    assert sum(w[:2])==sum(w[2:])==1
    words.append(w)
assert set(words)=={w for w in product((0,1),repeat=4)
                    if sum(w[:2])==sum(w[2:])==1}
# Actual cross row observer on the five selected positions: four
# named rows, full row-rank, simultaneous nullspace all e_i-e_O.
R=s.Matrix.hstack(s.eye(4),s.ones(4,1))
assert R.nullspace()==[s.Matrix([-1,-1,-1,-1,1])]
assert R[:,0:4]==s.eye(4)

def res(d,x):return x%d
def rad(d,s):return min(s%d,(-s)%d)
def diameter(d,phase):return min(max((j-p)%d for p in phase) for j in range(d))
def smithf(A):
    B=snf(A,domain=s.ZZ)
    return sorted(abs(int(B[i,i])) for i in range(min(B.shape)) if B[i,i])
def xpow(d,m,r):
    D=s.zeros(d)
    for j in range(d):
        i=(j+r)%d
        D[i,j]=m**((j+r)//d)
    return D

nexact=0
for d,weights,delta,raw,dualg in [
    (3,(1,0,1,0),2,3,(1,1)),
    (7,(3,0,3,0),4,15,(3,1)),
]:
    assert sum(weights)<d
    ps=[sum(a*b for a,b in zip(w,weights)) for w in words]
    ps0=[0]+ps
    h=[max((j-p)%d for p in ps0) for j in range(d)]
    assert min(h)==delta and sum(v-j for j,v in enumerate(h))==raw
    r=max(rad(d,p) for p in ps)
    assert r<delta<=2*r
    if d==3:assert delta==2*r and sorted(rad(d,p) for p in ps)==[0,1,1,1]
    if d==7:assert sorted(rad(d,p) for p in ps)==[0,1,3,3] and [h[j]-j for j in range(d)]==[4,4,4,1,1,1,0]
    for k in range(1,6):
        m=3*2**k
        # The old image addition is the O coefficient line divided by
        # its genuine Cartesian intersection with all four other lines.
        counts=Counter()
        for j in range(d):
            A=xpow(d,m,h[j]-j)
            counts.update(smithf(A))
        assert counts[m]==raw and counts[1]==d*d-raw
        # Branch powers act independently on the ML old Apéry slots.
        assert smithf(xpow(d,m,delta))==[1]*(d-delta)+[m]*delta
        # True native dual: phase-0 and duplicate axes split by a
        # unimodular basis change. Generate all sectors before selection.
        u,v=sorted(set(ps)-{0})
        du=[(j+u)%d for j in range(d)]
        dv=[(j+v)%d for j in range(d)]
        psd=[]
        for j in range(d):
            X=xpow(d,m,max(j,du[j]))
            Y=xpow(d,m,max(j,dv[j]))
            W=xpow(d,m,max(du[j],dv[j]))
            Z=s.zeros(d)
            psd.extend([s.Matrix.vstack(X,Z),s.Matrix.vstack(Z,Y),s.Matrix.vstack(W,-W)])
        H=hnf(s.Matrix.hstack(*psd))
        want=s.diag(*[xpow(d,m,i) for i in dualg])
        assert H==hnf(want)
        assert Counter(smithf(H))[m]==delta
        nexact+=1
# Independent circular-cover bound on actual no-carry four-site shifts.
cens=0
for d in range(2,31):
    for a0 in range(d):
        for a1 in range(d-a0):
            for b0 in range(d-a0-a1):
                for b1 in range(d-a0-a1-b0):
                    ps=[0,a0+b0,a0+b1,a1+b0,a1+b1]
                    ds=diameter(d,ps); r=max(rad(d,p) for p in ps)
                    assert r<=ds<=2*r
                    cens+=1
assert s.cyclotomic_poly(15,s.Symbol('t')).subs({s.Symbol('t'):1})==1
print(nexact,'mixed-prime native star/true dual profiles;',cens,'no-carry circular controls; exact common threshold, crossed word rows and unit-phase checks')
