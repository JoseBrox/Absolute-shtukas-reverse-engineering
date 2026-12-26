#!/usr/bin/env python3
"""Exact scalar Gram/interval checks, not a reconstruction of native W."""
from fractions import Fraction as Q
from itertools import product
from sympy import Matrix, eye

M=Matrix([[1,1,1,0,1,0],[2,0,1,1,0,0],[0,0,1,0,3,1]])
G=M*M.T
assert G==Matrix([[4,3,4],[3,6,1],[4,1,11]]) and G.det()==89
def gram(rows,n):
    L=Matrix(len(rows),n,lambda i,j:rows[i].get(j,0))
    return (eye(len(rows))+L*L.T).det(method='domain-ge')
def ref(m,g):
    N=6*m
    rows=[]
    for i in range(1,m):
        for j in range(3):
            rows.append({**{k:-M[j,k] for k in range(6)},
                         **{6*i+k:M[j,k] for k in range(6)}})
    rows += [{k:M[j,k] for k in range(6)} for j in range(3)]
    rows += [{i:1,N+i*g+j:-1} for i in range(N) for j in range(g)]
    assert len(rows)==3*m+6*m*g
    u=Q(2,g+2)
    P=1+21*u+108*u*u+89*u*u*u
    v=Q(2)**(g-1)*(g+2)
    block=P if m==1 else P**(m-2)*(eye(3)+(m+1)*u*G+u*u*G*G).det()
    assert gram(rows,N*(1+g)) == v**N*block

def paid(s,g):
    N=4*s+2
    xi=[0]+[2+4*i for i in range(s)]
    rows=[{0:1,1:-1}]
    for k in xi[1:]:
        rows += [{k:1,k+1:-1},{0:1,k:-1,k+2:-1,k+3:-1}]
    rows += [{i:1,N+k*g+j:-1} for k,i in enumerate(xi) for j in range(g)]
    rows += [{0:1}]
    assert len(rows)==2*s+2+(s+1)*g
    a=Q(g+3,2)
    z=2**((g+1)*(s+1))*(3*a+1)**s*(a+1+s*a/(3*a+1))
    assert gram(rows,N+(s+1)*g)==z

for m,g in product(range(1,6),range(4)):ref(m,g)
for s,g in product(range(1,7),range(4)):paid(s,g)

def inside(a,b):return b[0]<=a[0]<a[1]<=b[1]
def check(n,t,theta):
    w=Q(1,10); lam=Q(1,256); k=Q(1,16)
    xs=[i*w/n for i in range(n+1)]
    a=[-Q(3,2)+z-theta for z in xs]
    b=[Q(3,2)+z+theta for z in xs]
    f=[-1+k*z+theta for z in xs]
    e=[1-k*z-theta for z in xs]
    F=-lam/2+theta; E=lam/2-theta
    C=((a[t],b[n-t]),(F,E)); star=((a[t],b[n]),(F,e[n]))
    retained=list(range(t))+list(range(n-t+1,n+1))
    assert len(retained)+1==2*t+1
    assert a[t]-a[0]==b[n]-b[n-t]==t*w/n>0
    assert a[0]<a[t]<b[n-t]<b[n]
    for i in range(n+1):
        H=(a[i],b[i]);T=(f[i],e[i]);Hi=(a[t],b[i]);Ti=(F,e[i])
        if t<=i<=n-t:assert inside(H,C[0]) and inside(C[1],T)
        if i>=t:assert inside(H,star[0]) and inside(star[1],T)
        assert inside(Hi,star[0]) and inside(star[1],Ti)
        assert abs(xs[t]-xs[i])-2+2*theta<0
        if i<n:
            assert inside((a[i+1],b[i]),(a[i+1],b[i+1]))
            assert inside((f[i+1],e[i+1]),(f[i+1],e[i]))
    if n==3*t:
        assert t*w/n==w/3 and n-t+1==2*t+1

tests=0
for n in range(9,43):
    for t in range(1,(n+1)//2):
        for theta in (-Q(1,65536),Q(1,65536)):
            check(n,t,theta);tests+=1
print('Independently witnessed full-output reference Gram determinants: 20')
print('Shared paid detector Gram determinants: 24')
print('Actual augmented-zigzag and right-star endpoint/bridge checks:',tests)
print('Scope: exact coefficient/endpoint checks; no native rank, strict torsion, or full unaugmented bound.')
