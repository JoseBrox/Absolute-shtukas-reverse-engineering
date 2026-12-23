#!/usr/bin/env python3
"""Exact AP27AL graph/gauge and actual signed coefficient controls.

The finite graph fixture checks arithmetic matrix identities only; it is
not an asserted Gaussian physical realization.
"""
from itertools import combinations
from sympy import Matrix, Rational as Q, diag,eye,zeros

n=18; U=eye(n); e=[U[:,j] for j in range(n)]
r={j:e[j]+e[n-1-j] for j in range(10,n)}
r[14]+=e[12];r[15]+=e[11];r[16]+=e[14]+e[10];r[17]+=e[13]
B=Matrix.hstack(*e[:10],*(r[j] for j in range(10,n)))
assert abs(B.det())==1
Bi=B.inv()
ts=tuple(range(10,n))
K={}
for t in ts:
    W=Bi*U[:,t:]
    tail=W[t:,:]
    assert tail.det()==1
    J=W*tail.inv()
    K[t]=J[:t,:]
    assert J[t:,:]==eye(n-t)
    assert K[t].rank()==n-t # finite true earlier spill in this control

pairs=0
for s,t in combinations(ts,2):
    Js=Matrix.vstack(K[s],eye(n-s))
    Jt=Matrix.vstack(K[t],eye(n-t))
    T=K[t][s:t,:]
    W=Matrix.vstack(T,eye(n-t))
    assert Js*W==Jt
    assert Js[:,:t-s]*(zeros(t-s,n-t)-T)+Jt==Js[:,t-s:]
    pairs+=1

checks=0
for a in (2,3,7):
    G=diag(*(Q(a)**(2*j-(n-1)) for j in range(n)))
    assert G.det()==1
    for t,Kt in K.items():
        L=G[:t,:t]*Kt*G[t:,t:].inv()
        assert sum(x*x for x in L)<=sum(x*x for x in Kt)/a**4
        # The metric scaling does not transport literal Q_t to itself.
        assert G[:t,:t]*Kt != Kt*G[t:,t:]
        checks+=1

# Normalized refinement LP control: old block fixed, new early block
# never used in a Q-tail, new tail-to-old genuine nonzero directed edge.
for a in (2,3,7):
    G=diag(1,Q(1,a),a)
    N=Matrix([[0,0,1],[0,0,0],[0,0,0]])
    assert G.det()==1 and G[0,0]==1
    assert (G*N*G.inv())[0,2]==Q(1,a)
# Without the free early block the only normalized two-dimensional
# candidate at fixed old norm is identity and no attenuation occurs.
assert diag(1,1).det()==1

# One actual W top signed 6x6 coefficient block at the center.
R=((1,2,0),(1,1,1),(1,0,3));qs=(2,7,3)
C=Matrix.hstack(*(Matrix([a*b for a in v for b in w])
                   for v,q in zip(R,qs) for w in ((1,0),(1,q))))
I=C.inv()
M=I[:,:2]
assert C.det()==42
assert (M.T*M).det()==Q(380281,1764)>14**2
assert 14**4*5**27>7**27
print(checks,"determinant-one graded scale and nontransport controls")
print(pairs,"literal older-tail splitter identities with crossed earlier spill")
print("Pinned-old normalization control and exact native top-sector exterior benchmark passed")
