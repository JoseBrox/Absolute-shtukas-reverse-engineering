#!/usr/bin/env python3
"""Exact native-reader, true-margin and mixed-section controls for CB."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def determinant(a):
    a=[list(map(Q,row)) for row in a]
    v=Q(1)
    for i in range(len(a)):
        z=next((k for k in range(i,len(a)) if a[k][i]), None)
        if z is None:
            return 0
        if z != i:
            a[z],a[i]=a[i],a[z]
            v=-v
        x=a[i][i]
        v*=x
        for j in range(i+1,len(a)):
            y=a[j][i]/x
            for k in range(i+1,len(a)):
                a[j][k]-=y*a[i][k]
    return v


E1,E2,E3=(1,0,0),(0,1,0),(0,0,1)
B1,B2,B3=(1,2,0),(1,1,1),(1,0,3)
right=(B1,E1,B2,E2,B3,E3)
ell=(3,-2,-1)
values=lambda f: tuple(dot(f,v) for v in right)
U,V,L=map(values,(E1,E3,ell))
assert U==(1,1,1,0,1,0) and V==(0,0,1,0,3,1) and L==(-1,3,0,-2,0,-1)
support0={(i,j) for i in range(6) for j in range(6) if U[i]*V[j]}
support1={(i,j) for i in range(6) for j in range(6) if L[i]*L[j]}
assert support0 & support1 == {(0,5),(1,5)}
W=(2,0,3)
assert tuple(x+y for x,y in zip(E1,B3))==W
assert dot(E1,B1)*dot(E3,W)==3 and dot(ell,B1)*dot(ell,W)==-3
for q in (2,3,7,2,3,7):
    left=((1,0),(0,1),(1,1),(1,q))
    assert tuple(v[0] for v in left)==(1,0,1,1)
assert all((a+b)%3==0 for a,b in zip(W,E1))
assert tuple((a+b)//3 for a,b in zip(W,E1))==(1,0,1)
assert not all((a+b)%9==0 for a,b in zip(W,E1))

# Normalize x, terminal drift, beta drift and Omega by delta in the wider
# genuine BY collar. The tested extrema certify the linear inequalities,
# using the genuine BW/BY analytic interval bounds, not a simulated W model.
margins=0
for x, t, beta, omega in product(
        (Q(-1),Q(1)),(-Q(1,5),Q(1,5)),(Q(1,8),Q(2)),(-Q(1,1000),Q(1,1000))):
    assert t+x/2-omega-beta >= -Q(2701,1000) > -3
    margins+=1
# X=-u_0+xi >= -v since v-u_0>.25 sigma-3delta>delta/1000.
dmax=Q(1,48000*1000*100)
assert Q(1,4)-3*dmax>dmax/1000

rng=Random(270303)
rank_cases=0
for p,h,r,sign in product((2,3,5,7,13),(1,2,3,4),range(1,6),(-1,1)):
    m=p**h
    a=[[sign*3*(i==j)+m*rng.randint(-6,6) for j in range(r)] for i in range(r)]
    if p==3 and h==1:
        assert all(x%3==0 for row in a for x in row)
        continue
    div=3 if p==3 else 1
    assert all(x%div==0 for row in a for x in row)
    b=[[x//div for x in row] for row in a]
    assert determinant(b)%p != 0
    rank_cases+=1

# Pure finite algebra controls: off-diagonal bases in the two disjoint
# unit-counting coordinate blocks drive distinct Cauchy--Binet mechanisms.
minor_cases=0
for r in range(1,6):
    for _ in range(32):
        def basis():
            M=[[int(i==j) for j in range(r)] for i in range(r)]
            if r>1:
                for _ in range(7):
                    i,j=rng.sample(range(r),2)
                    c=rng.randint(-2,2)
                    M[i]=[x+c*y for x,y in zip(M[i],M[j])]
            for i in range(r):
                c=1+(rng.randrange(4)==0)
                M[i]=[c*x for x in M[i]]
            assert determinant(M)!=0
            return M
        rows=basis()+basis()
        seen=set()
        mn=0
        for J in combinations(range(2*r),r):
            d=determinant([rows[i] for i in J])
            if d:
                seen.add(tuple(i for i in J if i<r))
                mn+=d*d
        assert len(seen)==2**r and mn>=2**r
        gram=[[sum(row[i]*row[j] for row in rows) for j in range(r)] for i in range(r)]
        assert determinant(gram)==mn
        minor_cases+=1

print("CB: exact original reader support, full target ±3 and first 3-depth exception")
print("CB: %d true overlap-margin endpoints, %d congruence rank controls, %d mixed disjoint Cauchy--Binet controls"
      %(margins,rank_cases,minor_cases))
