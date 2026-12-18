#!/usr/bin/env python3
"""A deliberately declared four-lane recoding; no old K4/star physical identification."""
from collections import Counter
from itertools import combinations
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form as snf

# Actual d=3 star weights from the four CP216 rows at the U5 cut.
# The separate four-coordinate recoding below chooses explicitly that
# the leaf labels 1,2,3,4 are sockets for the literal K4 fold matrix.
d=3
ph=[0,0,1,1,2]
bad=((4,),(2,),(1,3))  # u,v,discard; both literal old color halves represented
good=((3,),(2,),(1,4))
for F in (bad,good):
    assert [len(r) for r in F]==[1,1,2]
    assert F[0][0] in (3,4) and F[1][0] in (1,2)

def xpow(d,m,r):
    X=s.zeros(d)
    for j in range(d):X[(j+r)%d,j]=m**((j+r)//d)
    return X
def normed_restriction(A,nd):
    # The retained coordinates come first; HNF triangularity computes
    # the exact integral intersection, not merely rational support.
    A=hnf(A)
    assert not any(A[nd:,:nd])
    return A[:nd,:nd]
def smith(A):
    B=snf(A,domain=s.ZZ)
    return sorted(abs(int(B[i,i])) for i in range(A.rows) if B[i,i])
N=0
for m in (6,12,24,48):
    for e in (1,2,3):
        q=d*e
        J=s.eye(q)
        pairs=tuple(combinations(range(5),2))
        source=[]
        for i,j in pairs:
            w=min((ph[i]-ph[j])%d,(ph[j]-ph[i])%d)
            delta=s.Matrix([int(k==i)-int(k==j) for k in range(1,5)])
            source.append(s.kronecker_product(delta,xpow(q,m,e*w)))
        W=hnf(s.Matrix.hstack(*source))
        for F in (bad,good):
            C=s.Matrix([[int(k in R) for k in range(1,5)] for R in F])
            H=hnf(s.kronecker_product(C,J)*W)
            assert smith(H)==[1]*(3*q-e)+[m]*e
            post=normed_restriction(H,2*q)
            order=[k for R in F for k in R]
            P=s.Matrix([[int(k==j) for j in range(1,5)] for k in order])
            pre=normed_restriction(s.kronecker_product(P,J)*W,2*q)
            actual=post.inv()*pre
            assert all(x.q==1 for x in actual)
            if F==bad:
                assert smith(pre)==[1]*(2*q-2*e)+[m]*(2*e)
                assert smith(post)==[1]*(2*q-e)+[m]*e
                assert smith(actual)==[1]*(2*q-e)+[m]*e
            else:
                assert pre==post and smith(actual)==[1]*(2*q)
            assert C*s.ones(4,1)==s.Matrix([1,1,2])
            N+=1
print(N,'exact branch-lane recoding HNFs; same Walsh count/whole folded Smith, one mixed-prime restriction defect versus none')
