#!/usr/bin/env python3
"""Exact AP27AH mixed literal right-graph controls, not a Gaussian metric."""
from itertools import product, combinations
from sympy import Matrix, Rational as Q, diag, eye, zeros

n=18; I=eye(n); e=[I[:,j] for j in range(n)]
r={j:e[j]+e[n-1-j] for j in range(10,n)}
r[14]+=e[12]; r[15]+=e[11]; r[16]+=e[14]+e[10]; r[17]+=e[13]
t1=10; mids=(11,12,13,14); ends=(15,16,17)
rv=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
def stack(a,x):
    return Matrix.vstack(*(u*x for u in a))
def projector(t,tail):
    B=Matrix.hstack(*e[:t],*(tail[j] for j in range(t,n)))
    assert abs(B.det())==1
    return B*diag(*(1 if j<t else 0 for j in range(n)))*B.inv()
P={t:projector(t,r) for t in (t1,*mids)}
Qp={t:diag(*(1 if j<t else 0 for j in range(n))) for t in ends}
def raw(m,t):
    lists=(e[:t1],[r[j] for j in range(t1,n)],e[:m],
           [r[j] for j in range(m,n)],e[:t],e[t:])
    A=Matrix.hstack(*(stack(rv[k],x) for k,L in enumerate(lists) for x in L))
    J=Matrix.hstack(*(stack(eye(6)[:,k],x) for k,L in enumerate(lists) for x in L))
    assert abs(A.det())==3**(t-t1)
    return J*A.inv()
Y=eye(3*n)
y1,y2,y3=(Y[k*n:(k+1)*n,:] for k in range(3))
top=raw(mids[-1],ends[-1])
all_L={}
checks=0
for m,t in product(mids,ends):
    p,q=P[m],Qp[t]
    a=-3*P[t1]*y1+2*P[t1]*y2+P[t1]*q*y3
    c=p*y2-2*a; d=(I-p)*y2
    g=(q*y3-c)/3; f=(I-q)*y3; b=y1-a-c-g
    L=raw(m,t)
    assert L==Matrix.vstack(a,b,c,d,g,f)
    assert all(x.q==1 for x in 3*L)
    core=top*diag(I,p,q)
    assert core[3*n:4*n,:]==zeros(n,3*n) and core[5*n:6*n,:]==zeros(n,3*n)
    suffix=Matrix.vstack(zeros(3*n,3*n),d,zeros(n,3*n),f)
    assert L==core+suffix
    all_L[m,t]=L
    checks+=3*n
rects=0
for (m0,m1),(t0,t1x) in product(combinations(mids,2),combinations(ends,2)):
    assert all_L[m1,t1x]-all_L[m1,t0]-all_L[m0,t1x]+all_L[m0,t0]==zeros(6*n,3*n)
    rects+=1
# One common physical suffix projection is not a valid literal minus3 branch.
wrong=(I-P[12])*e[16]
assert wrong!=zeros(n,1) and Qp[15]*wrong!=zeros(n,1)
assert (I-Qp[15])*e[16]==e[16]
# Exact one-frame metric controls: all r and positive opposite e tails have
# literal orthogonal summands; the ordinary earlier projections remain skew.
B=Matrix.hstack(e[8],e[9],*(r[i] for i in range(10,n)),*(e[i] for i in range(10,n)))
assert abs(B.det())==1
V=B.inv()
angles=0
for s,j in product((1,2,3),repeat=2):
    G=V.T*diag(*(Q(1+((k+s)%7),1+((k+j)%5)) for k in range(n)))*V
    def vol2(cols):
        C=Matrix.hstack(*cols)
        return (C.T*G*C).det()
    c0=vol2(e[:mids[0]])*vol2([r[i] for i in range(mids[0],n)])
    q0=vol2(e[:ends[0]])*vol2(e[ends[0]:])
    for m,t in product(mids,ends):
        assert vol2(e[:m])*vol2([r[i] for i in range(m,n)])<=c0
        assert vol2(e[:t])*vol2(e[t:])<=q0
        angles+=1
print(checks,"literal original inverse/one-upper-vertex integral basis cases")
print(rects,"zero mixed differences across genuine finite marker rectangles")
print(angles,"exact signed splitting-volume monotonicity checks; hostile wrong-frame 3−")
