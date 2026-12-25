#!/usr/bin/env python3
"""Exact AP27CN algebra controls; Python 3 and SymPy. Not a Gaussian model."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random
from sympy import Matrix, Rational as R, eye, zeros, diag

def norms_squared(lam, c):
    return 1+(lam-c)**2/(1-c*c), 1/(1-c*c)

scalar = 0
for j in range(41):
    lam = Q(j, 8)
    if lam*lam <= 2:
        c = lam/2
        optimum = 1/(1-c*c)
    else:
        c = 1/lam
        optimum = lam*lam
    assert max(norms_squared(lam,c)) == optimum
    for i in range(-99, 100):
        trial = Q(i,100)
        assert max(norms_squared(lam,trial)) >= optimum
        scalar += 1

roots = 0
for i in range(1,13):
    p = Q(i,50)
    c = 2*p/(1+p*p)
    v = (1-p*p)/(1+p*p)
    assert c*c+v*v == 1
    for j in range(1,9):
        a = Q(j,4)
        m2 = 1+a*a
        lam = c+a*v
        if c*c*m2 > a*a or lam*c > 1:
            continue
        assert lam > a and m2-lam*lam >= 0
        assert lam-m2*c >= 0
        assert (lam-m2*c)**2 == a*a*(m2-lam*lam)
        assert norms_squared(lam,c)[0] == m2
        assert max(norms_squared(lam,c)) <= m2
        roots += 1

def psd(A):
    return all(A.extract(ix,ix).det() >= 0 for k in range(1,A.rows+1)
               for ix in combinations(range(A.rows),k))

L = diag(R(1,2),1,R(7,5))
Cbest = diag(0,0,R(3,5))
I = eye(3)
def feasible(C):
    B = I-C.T*C
    return psd(2*B-I) and psd(B-(L-C).T*(L-C))

assert feasible(Cbest)
best = (I-Cbest.T*Cbest).det()
assert best == R(16,25)
rng=Random(2703)
cross = 0
for _ in range(110):
    C = diag(R(7,100),R(1,10),R(rng.randrange(63,69),100))
    for i in range(3):
        for j in range(3):
            if i!=j:
                C[i,j]=R(rng.randrange(-1,2),100)
    if not feasible(C): continue
    S = I-C.T*C
    assert 0 < S.det() < best
    assert S.det() <= S[0,0]*S[1,1]*S[2,2]
    cross += 1
assert cross > 80

r=2;t=2;k=1;n=r+k+t
joint=0
for j in range(1,21):
    L = Matrix([[1,j],[0,1]])
    E = zeros(n)
    E[:r,:r] = eye(r)
    E[:r,r+k:] = L
    F = diag(0,0,0,1,1)
    assert E*E==E and F*F==F and F*E==zeros(n)
    assert (E*F)[:r,r+k:]==L
    # Integral marked split identity in arbitrary unimodular coordinates.
    T=eye(n)
    for _ in range(8):
        a,b=rng.sample(range(n),2)
        T[:,a]=T[:,a]+rng.randrange(-3,4)*T[:,b]
    A=T*E*T.inv(); B=T*F*T.inv()
    C=A*(eye(n)-B); D=eye(n)-B-C
    assert abs(T.det())==1 and all(z.q==1 for M in (A,B,C,D) for z in M)
    assert A*D==zeros(n) and B*D==zeros(n)
    assert C==T*diag(1,1,0,0,0)*T.inv()
    assert D==T*diag(0,0,1,0,0)*T.inv()
    assert L.det()==1 and (L.T*L).det()==1
    assert (L.T*L)[1,1]==j*j+1
    # Original pure target uses earlier paid factor 3, late unit, independently of Gram.
    target=T[:,0:2].row_join(T[:,3:5])
    paid=target*diag(3,3,1,1)
    H=eye(n)+Matrix([1,j,2,1,0])*Matrix([1,j,2,1,0]).T
    assert (paid.T*H*paid).det()==3**(2*r)*(target.T*H*target).det()
    joint += 1
print(f"{scalar} exact scalar tolerance comparisons; {roots} exact algebraic lower-root certificates.")
print(f"{cross} feasible nonspectral cross matrices with strictly smaller mixed determinant than the optimally paired control.")
print(f"{joint} integral one-way projector splits, integer minor controls and unchanged paid-volume index checks.")
