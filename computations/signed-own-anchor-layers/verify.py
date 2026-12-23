#!/usr/bin/env python3
"""Ordinary own-anchor layers on the genuine signed AP27J hostile atoms."""
from fractions import Fraction as F
from sympy import Matrix, eye, kronecker_product
from sympy.matrices.normalforms import hermite_normal_form as hnf

b = F(1,4800)
vectors = {'1-': (1,0,0), '2-': (0,1,0), '2+': (1,1,1), '3+': (1,0,3)}
q = {'1-': 7, '2-': 2, '2+': 7, '3+': 2}

def integer(A):
    assert all(x.q==1 for x in A)
    return A.applyfunc(int)

def local_reading(p, u, y, right_threshold, left_offset):
    shifts = (-4*u-(F(7,2)+6*u)*y, y, 4*u+(F(5,2)+6*u)*y)
    names = ('1-','2-','3+') if u < right_threshold else ('1-','2+','3+')
    cols = [Matrix(vectors[r])*(q[r] if shifts[int(r[0])-1]>=left_offset else 1)
            for r in names]
    return hnf(Matrix.hstack(*cols, p*eye(3)))

def meet(tensors, floor):
    sums = Matrix.hstack(*(integer(floor*A.inv().T) for A in tensors))
    return integer(floor*hnf(sums).inv().T)

def vp(n, p):
    n=abs(int(n))
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k

def rankp(A,p):
    rows=[[int(x)%p for x in A.row(i)] for i in range(A.rows)]
    h=0
    for j in range(A.cols):
        k=next((k for k in range(h,A.rows) if rows[k][j]),None)
        if k is None:
            continue
        rows[h],rows[k]=rows[k],rows[h]
        inv=pow(rows[h][j],-1,p)
        rows[h]=[(inv*x)%p for x in rows[h]]
        for k in range(h+1,A.rows):
            c=rows[k][j]
            rows[k]=[(x-c*y)%p for x,y in zip(rows[k],rows[h])]
        h+=1
    return h

def tensor_power(A,k):
    out=eye(1)
    for _ in range(k):
        out=kronecker_product(out,A)
    return out

cases = [
    (2,b/2,[(b/4,0),(-b/2,b/2),(3*b/4,0)]),
    (7,b/4,[(b/8,-b/2),(b/2,b/2),(b/2,-b)]),
]
for p,r,points in cases:
    S = [local_reading(p,u,y,r,b/4) for u,y in points]
    assert all(abs(A.det())==p for A in S)
    assert abs(meet(S,p).det())==p**2
    for N in (1,2,3):
        strict=[tensor_power(A,N) for A in S]
        d=p**N
        B=strict[0]
        K=meet(strict,d)
        Q=integer(B.inv()*K)
        assert vp(Q.det(),p)<=sum(vp(integer(B.inv()*meet([B,A],d)).det(),p) for A in strict[1:])
        n=Q.rows
        own_coeff=[vp(hnf(Matrix.hstack(Q,p**m*eye(n))).det(),p) for m in range(N+1)]
        assert own_coeff[0]==0 and own_coeff[-1]==vp(Q.det(),p)
        layers=[]
        for m in range(N):
            # A_m is the genuine inverse image of Q under multiplication by p^m.
            dualsum=hnf(Matrix.hstack(d*eye(n),integer(d*p**m*Q.inv().T)))
            Am=integer(d*dualsum.inv().T)
            integer(Q.inv()*(p**m*Am))
            layer=n-rankp(Am,p)
            assert layer==own_coeff[m+1]-own_coeff[m]
            layers.append(layer)
        assert sum(layers)==vp(Q.det(),p)
        print(f'p={p}, slots={N}, rows={n}: own layers={layers}, index={sum(layers)}')
