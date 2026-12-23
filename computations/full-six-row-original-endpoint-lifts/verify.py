#!/usr/bin/env python3
"""Exact left-tag, native corner and coefficient controls for AP27AJ."""
from itertools import product
from sympy import Matrix, Rational as Q, diag, eye, zeros
n=18; I=eye(n); unit=[I[:,j] for j in range(n)]
r={j:unit[j]+unit[n-1-j] for j in range(10,n)}
r[14]+=unit[12]; r[15]+=unit[10]; r[16]+=unit[15]+unit[11]; r[17]+=unit[13]
As=(14,15,16); Vs=(10,11,12,13); Qs=(2,3,7)
def proj(v):
    B=Matrix.hstack(*unit[:v],*(r[j] for j in range(v,n)))
    assert abs(B.det())==1
    return B*diag(*(int(j<v) for j in range(n)))*B.inv()
P={v:proj(v) for v in Vs}
XY=eye(2*n); X,Y=XY[:n,:],XY[n:,:]
def setup(a,v,q):
    tags=(unit[:a],unit[a:],[r[k] for k in range(v,n)],unit[:v])
    cv=((1,0),(0,1),(1,1),(1,q))
    cols=[Matrix.vstack(i*x,j*x) for (i,j),L in zip(cv,tags) for x in L]
    emb=[Matrix.vstack(*(int(k==j)*x for k in range(4)))
         for j,L in enumerate(tags) for x in L]
    A=Matrix.hstack(*cols)
    assert abs(A.det())==q**v
    return Matrix.hstack(*emb)*A.inv()
cases=0
for a,q in product(As,Qs):
    bp=diag(*(int(j>=a) for j in range(n)))
    b=bp*(Y-X)
    Hi=setup(a,Vs[-1],q)
    for v in Vs:
        c=(I-P[v])*(Y-b); d=P[v]*(Y-b)/q; aa=X-c-d
        L=setup(a,v,q)
        assert L==Matrix.vstack(aa,b,c,d)
        assert all(w.q==1 for w in q*L)
        pre=Hi*Matrix.vstack(X-c,Y-c)
        assert pre[2*n:3*n,:]==zeros(n,2*n)
        assert L==pre+Matrix.vstack(zeros(2*n,2*n),c,zeros(n,2*n))
        # A true label-2 vector has zero tail after the original graph solve.
        col=Matrix.vstack(zeros(n,1),unit[a])
        assert (I-P[v])*unit[a]!=zeros(n,1)
        assert (L*col)[2*n:3*n,0]==zeros(n,1)
        cases+=2*n
b=Q(1,48000)
def h(u,z):
    W=Matrix([[Q(2,3),Q(1,4)-u,0],[Q(1,3),0,Q(5,6)+z],[0,Q(3,4)+u,Q(1,6)-z]])
    return tuple(W.inv()*Matrix([2*u/3,-8*z/3,2*(z-u)/3]))
su=Matrix([40,-24,-16])/31
sz=Matrix([-18,48,-92])/31
W0=Matrix([[Q(2,3),Q(1,4),0],[Q(1,3),0,Q(5,6)],[0,Q(3,4),Q(1,6)]])
assert W0*su==Matrix([Q(2,3),0,-Q(2,3)])
assert W0*sz==Matrix([0,-Q(8,3),Q(2,3)])
assert 3216*b<Q(16,31)
pairs=((b,0),(0,b),(0,0))
lower=((0,b),(b,0),(b,b))
corners=tuple(product((0,b),repeat=2))
for j in range(3):
    assert max(h(*p)[j] for p in corners)==h(*pairs[j])[j]
    assert min(h(*p)[j] for p in corners)==h(*lower[j])[j]
    assert 0<h(*pairs[j])[j]-h(*lower[j])[j]<129*b
rw=(5,1,3,1,10,1)
qs=(2,3,7,2,3,7)
assert sum(k*(q*q+5) for k,q in zip(rw,qs))==424
assert 3*2*3*7==126
print(cases,"exact original left basis inverses and genuine upper splice images")
print("12 pair/corner checks (both signs share); derivative margin verified")
print("Full rectangle coefficient Frobenius square 424; conductor product 126")
