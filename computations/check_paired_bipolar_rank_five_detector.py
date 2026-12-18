#!/usr/bin/env python3
"""Exact paired phase, old joint kernel embedding, weighted profiles, rank 3/4 boundary."""
from fractions import Fraction
from itertools import product

from sympy import Matrix, ZZ, diag, eye, kronecker_product as kp, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

C=Matrix([[0,-1],[1,-1]])
H=Matrix([[0,-1],[-1,0]])
R=zeros(3)
for i in range(3): R[(i+1)%3,i]=1
Z=Matrix([[1,0,0],[0,0,1],[0,1,0]])
F=Matrix([
 [-1,1,0,0,-1,0,0,0,0,0],
 [1,-1,0,-1,1,0,0,0,0,0],
 [0,1,-1,0,-1,1,-1,0,-1,2],
 [0,0,1,-2,0,0,0,0,0,0],
 [2,-3,2,0,1,1,1,-3,-3,0],
 [0,0,0,0,0,-1,0,1,1,0],
 [1,0,-1,-2,1,0,-1,1,1,0],
 [0,0,0,0,0,1,0,-1,-1,1],
 [-1,3,-1,0,-3,-2,-2,3,1,0],
 [0,0,0,0,0,0,-1,0,0,-2],
])
assert abs(F.det())==1
assert all(A*F==F*A for A in (kp(H,diag(Z,H)),kp(C,diag(R,C))))
lam=Matrix([[1,0,0,0,0]])
l0=Matrix([[-1,1,0,0,-1]])
l1=Matrix([[-1,0,1,1,0]])
v=Matrix([1,0,0,1,-1])
v0=Matrix([-2,-2,-1,-1,-1])
v1=Matrix([-2,-1,-2,1,1])
E=eye(2)
lam_full=kp(E,lam)
dual_full=kp(E,v.T)
assert lam_full*F==diag(l0,l1)
assert dual_full*F.inv().T==diag(v0.T,v1.T)
assert lam*v==Matrix([[1]])

def snf(A):
    D=smith_normal_form(A,domain=ZZ)
    return [abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i]]

L=Matrix.vstack(lam,l0,l1)
V=Matrix.hstack(v,v0,v1)
assert L*V==Matrix([[1,-2,-2],[0,1,0],[0,0,1]])
assert snf(L)==snf(V)==[1,1,1]
n0=Matrix([0,1,0,0,1]);n1=Matrix([0,0,-1,1,0])
B=Matrix.hstack(V,n0,n1)
assert abs(B.det())==1
c1=3*v+v0+n0
c0=2*v+v1+n1
A=Matrix.hstack(c1,c0)
Dual_B=Matrix([[1,1,0,-3,-2],[0,0,1,0,0]])*B.inv()
assert Dual_B*A==eye(2)
original_off=kp(E,Matrix([[1,0]]))
original_on=diag(Matrix([[1,0]]),Matrix([[0,1]]))
assert lam_full*kp(E,A)==dual_full*kp(E,Dual_B.T)==original_off
assert lam_full*F*kp(E,A)==dual_full*F.inv().T*kp(E,Dual_B.T)==original_on
assert all(z.q==1 for z in Dual_B)

def u_power(b,n=7,m=6):
    S=zeros(n)
    for k in range(n):
        S[(b+k)%n,k]=m**((b+k)//n)
    return S

n=7
O=zeros(n)
J=Matrix.vstack(Matrix.hstack(u_power(5),O),Matrix.hstack(-u_power(5),u_power(7)))
J0=diag(u_power(4),u_power(5))
J1=diag(u_power(5),u_power(4))
Top=Matrix.vstack(u_power(8),u_power(8))
Jsharp=Matrix.vstack(Matrix.hstack(u_power(0),u_power(2)),Matrix.hstack(u_power(0),O))
old=Matrix([[1,0]])
tagged_I=eye(n)
img_profiles=[]
for i in (J,J0,J1,Top,eye(2*n),Jsharp):
    # With a primitive receiver pair independent input columns range over the two
    # actual projected modules, irrespective of how J is generated.
    primal = kp(lam_full*F,tagged_I)
    dual = kp(dual_full*F.inv().T,tagged_I)
    # physical-major reorder of the 5 literal repeated source registers
    k=i.cols
    src=zeros(10*n,5*k)
    for j in range(5):
        src[j*n:(j+1)*n,j*k:(j+1)*k]=i[:n,:]
        src[(5+j)*n:(6+j)*n,j*k:(j+1)*k]=i[n:,:]
    # Original 2-copy read uses the SAME physical-major source ordering.
    src2=zeros(4*n,2*k)
    for j in range(2):
        src2[j*n:(j+1)*n,j*k:(j+1)*k]=i[:n,:]
        src2[(2+j)*n:(3+j)*n,j*k:(j+1)*k]=i[n:,:]
    original=hermite_normal_form(kp(original_on,tagged_I)*src2)
    assert hermite_normal_form(primal*src)==hermite_normal_form(dual*src)==original
    if i in (J0,J1,eye(2*n)): assert original==hermite_normal_form(i)
    img_profiles.append(snf(original))
def vp(x,p):
    k=0
    while x%p==0:x//=p;k+=1
    return k
for p,h in product((2,3),range(1,5)):
    assert Fraction(sum(max(0,h-vp(e,p)) for e in img_profiles[0])-sum(max(0,h-vp(e,p)) for e in snf(J)),8*n)==Fraction(1,28)
    assert Fraction(sum(max(0,h-vp(e,p)) for e in img_profiles[5])-sum(max(0,h-vp(e,p)) for e in snf(Jsharp)),8*n)==Fraction(1,28)

# Independent finite elimination check of the rank 3/4 obstruction at char 2.
def null_basis(eqs,N):
    rows=eqs[:]
    k=0;ys=[]
    for j in range(N):
        s=next((r for r in range(k,len(rows)) if (rows[r]>>j)&1),None)
        if s is None:continue
        rows[k],rows[s]=rows[s],rows[k]
        for t in range(len(rows)):
            if t!=k and (rows[t]>>j)&1:rows[t]^=rows[k]
        ys.append(j);k+=1
    return [(1<<j)|sum(((rows[t]>>j)&1)<<i for t,i in enumerate(ys))
            for j in range(N) if j not in ys]

def inverse(M,n):
    X=[x|(1<<(i+n)) for i,x in enumerate(M)]
    for i in range(n):
        j=next((j for j in range(i,n) if (X[j]>>i)&1),None)
        if j is None:return
        X[i],X[j]=X[j],X[i]
        for k in range(n):
            if k!=i and ((X[k]>>i)&1):X[k]^=X[i]
    return [x>>n for x in X]
counts=[]
for h in (0,1):
    m=3+h;N=2*m;X1=diag(Z,eye(h));X2=diag(R,eye(h))
    equations=[]
    for S in (kp(H,X1),kp(C,X2)):
        for i,j in product(range(N),repeat=2):
            equations.append(sum((int(S[k,j])%2)<<(i*N+k) for k in range(N)) ^
                             sum((int(S[i,k])%2)<<(k*N+j) for k in range(N)))
    equations.extend(1<<((i*m)*N+(1-i)*m+j) for i in range(2) for j in range(m))
    Q=null_basis(equations,N*N);ct=0
    for b in range(1<<len(Q)):
        f=0
        for i,k in enumerate(Q):
            if (b>>i)&1:f^=k
        A=[(f>>(i*N))% (1<<N) for i in range(N)]
        r0,r1=A[0]%(1<<m),A[m]>>m
        if not (r0 and r1 and r0!=r1):continue
        inv=inverse(A,N)
        if inv is None:continue
        ct+=1
        for v in range(1,1<<m,2):
            v0=sum(((row&v).bit_count()%2)<<j for j,row in enumerate(inv))
            v1=sum(((row&(v<<m)).bit_count()%2)<<j for j,row in enumerate(inv))
            if (v0>>m) or v1%(1<<m):continue
            assert v0==(v1>>m)
    counts.append((len(Q),ct))
assert counts==[(3,1),(7,12)]
print("exact bipolar F, paired old joint-kernel embedding, six mixed-prime inherited profiles (including true evaluation dual), and all 1/12 primal-active invertible rank-3/4 mod-2 candidates checked")
