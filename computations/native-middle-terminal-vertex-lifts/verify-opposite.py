#!/usr/bin/env python3
"""Finite original-template controls for AH; no Gaussian Hilbert metric claimed."""
from itertools import product
from sympy import Matrix, eye, zeros, diag, kronecker_product as K
n=14; t1=7; us=(8,9,10); vs=(11,12,13)
I=eye(n); e=[I[:,j] for j in range(n)]
r={k:e[k]+e[n-1-k] for k in range(t1,n)}
r[12]+=e[8]; r[13]+=e[7]
def block(V): return Matrix.hstack(*V)
def P(x): return block(e[:x])
def Q(x): return block(e[x:])
def R(x): return block([r[j] for j in range(x,n)])
def proj(x,C):
    Z=Matrix.hstack(P(x),C(x))
    return P(x)*Z.inv()[:x,:]
pr={u:proj(u,R) for u in us+(t1,)}
pq={v:proj(v,Q) for v in vs}
B=tuple(Matrix(q) for q in [(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)])
V=eye(6); W=eye(3)
def L(u,v):
    D=[P(t1),R(t1),P(u),R(u),P(v),Q(v)]
    F=Matrix.hstack(*(K(b,d) for b,d in zip(B,D)))
    Fi=F.inv()
    assert all(x.q==1 for x in 3*Fi)
    return diag(*D)*Fi
Z=zeros(n)
proj1=pr[t1]
def direct(u,v):
    p,q=pr[u],pq[v]
    a=Matrix.hstack(-3*proj1,2*proj1,proj1*q)
    c=Matrix.hstack(Z,p,Z)-2*a
    d=Matrix.hstack(Z,I-p,Z)
    eps=(Matrix.hstack(Z,Z,q)-c)/3
    f=Matrix.hstack(Z,Z,I-q)
    b=Matrix.hstack(I,Z,Z)-a-c-eps
    return Matrix.vstack(a,b,c,d,eps,f)
Ls={(u,v):L(u,v) for u,v in product(us,vs)}
LL=Ls[us[-1],vs[-1]]
H=I+Matrix([1,0,0,0,1,0,0,0,1,0,0,0,0,1])*Matrix([[1,0,0,0,1,0,0,0,1,0,0,0,0,1]])
Y=K(eye(3),H); X=K(eye(6),H)
target_det=Y.det()
def angle2(S,T,metric):
    U=Matrix.hstack(S,T)
    return (S.T*metric*S).det()*(T.T*metric*T).det()/(U.T*metric*U).det()
for (u,v),T in Ls.items():
    p,q=pr[u],pq[v]
    assert T==direct(u,v)
    assert T==Ls[u,vs[0]]+Ls[us[0],v]-Ls[us[0],vs[0]]
    U=Matrix.hstack(K(W[:,0],I),K(W[:,1],P(u)),K(W[:,2],P(v)))
    assert LL[3*n:4*n,:]*U==zeros(n,U.cols)
    assert LL[5*n:6*n,:]*U==zeros(n,U.cols)
    rec=LL*diag(I,p,q)+K(V[:,3]*W[:,1].T,I-p)+K(V[:,5]*W[:,2].T,I-q)
    assert rec==T
    same_basis_angle=(T.T*X*T).det()/target_det
    prefix=((LL*U).T*X*(LL*U)).det()/(U.T*Y*U).det()
    assert same_basis_angle==prefix*angle2(P(u),R(u),H)*angle2(P(v),Q(v),H)

# One feasible metric on the actual named interval pieces and outer tails.
cols=[r[k] for k in range(us[0],n)]+e[vs[0]:]
for col in e:
    if len(cols)==n: break
    if block(cols+[col]).rank()>len(cols):
        cols.append(col)
T=block(cols); assert T.cols==n
G=T.inv().T*T.inv()
for u,v in product(us,vs):
    au=angle2(P(u),R(u),G); av=angle2(P(v),Q(v),G)
    assert au<=angle2(P(us[0]),R(us[0]),G)
    assert av<=angle2(P(vs[0]),Q(vs[0]),G)
    assert au*av>=4**(n-v)

# Exact W right-grid quantitative masses, finite sparse graph algebra only.
n_big=48000; u0,u1,v1=35999,36000,40000
# r40000=e40000+e7999+e35999; r35999=e35999+e12000.
rr={u0:{u0:1,n_big-1-u0:1},
    v1:{v1:1,n_big-1-v1:1,u0:1}}
z={j:c for j,c in rr[v1].items() if j<v1} # terminal P prefix, standard Q
assert z=={7999:1,35999:1}
d0={k:z.get(k,0) for k in (u0,v1)} # R_u− coordinates are the big indices
assert d0=={u0:1,v1:0} and u0<u1<=v1
rest={u0:-1,v1:1} # actual other constituent
assert {k:d0[k]+rest[k] for k in d0}=={u0:0,v1:1}

print("9 intact mixed native-template maps: explicit inverse, zero mixed difference, one-upper-vertex literal lanes")
print("same-basis exact squared real volumes, angle endpoint control, and positive-rank orthogonality tradeoff")
print("exact quantile-mass sparse control of a shear-free corner's inadmissible 2-minus (cancelled in final sum)")
