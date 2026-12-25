#!/usr/bin/env python3
"""CI finite controls. Python 3 and SymPy. No floating point, network, or project imports."""
from math import gcd
from sympy import Matrix, eye, zeros, diag
from sympy.matrices.normalforms import hermite_normal_form

def submodule(M,m):
    # Preimage lattice in Z^n of the ACTUAL mod-m column image. No saturation.
    return hermite_normal_form(M.row_join(m*eye(M.rows)))

def coord(D,Y):
    return D.inv()*Y

def integral(M):
    return all(z.q==1 for z in M)

def same(A,B,m):
    return submodule(A,m)==submodule(B,m)

def lengths_count(D,m):
    return m**D.rows//abs(int(D.det()))

def rank_increase(D,Y,m):
    return lengths_count(submodule(D.row_join(Y),m),m)//lengths_count(D,m)

def coljoin(cs): return Matrix.hstack(*cs)

d=4; n=2*d
r=[eye(n)[:,i] for i in range(d)]
f=[eye(n)[:,d+i] for i in range(d)]
g=[a+b for a,b in zip(r,f)]
p0=coljoin(r)
pa=coljoin(r+f[:1]); pu=coljoin(r+f[:2]); pt=coljoin(r+f[:3])
ra=coljoin(g[1:]); ru=coljoin(g[2:])
qt=f[3]
right=[Matrix(v) for v in [(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]]
from sympy import kronecker_product as kron
def array(domains): return coljoin([kron(v,D) for v,D in zip(right,domains)])
def term(Y): return kron(right[-1],Y)
Kreal=coljoin(g[1:3])
assert same(pa.row_join(Kreal),pt,9)
assert pt.row_join(qt).det() in (-1,1)
checks=cases=inertia=0
for s in (-3,-2,-1,0,1,2,3):
    Rt=g[3]+s*g[2]; alt=f[3]+s*f[2]
    pi0=diag(*([0]*d+[1]*d)); assert pi0*Rt==alt
    N=s*f[2]*f[3].T; T=eye(n)+N
    assert N*N==zeros(n) and N*pt==zeros(n,pt.cols) and T*qt==alt and T.det()==1
    assert abs(pt.row_join(Rt).det())==abs(pt.row_join(alt).det())==1
    true=array([pa,ra,pu,ru,pt,qt]); false=array([pa,ra,pu,ru,pt,alt])
    assert diag(eye(n),eye(n),T)*true==false
    scalarQ=Matrix([[2,-1],[-1,2]])
    for residual in [eye(d),eye(d)+Matrix([1,2,-1,3])*Matrix([1,2,-1,3]).T]:
        H=kron(scalarQ,residual); defect=T.T*H*T-H
        assert defect.rank()==2*N.rank()
        if s:
            # Positive and negative squares, after restricting to span{x,Nx}.
            Z=coljoin([f[3],N*f[3]])
            assert (Z.T*defect*Z).det()<0
        inertia+=1
    for m in [2,3,4,5,7,9,27]:
        uf=submodule(false,m); ut=submodule(true,m)
        assert uf.det()==ut.det()
        for D,F,U in [(false,alt,uf),(true,qt,ut)]:
            want=submodule(coljoin([pa,3*Kreal,F]),m)
            # Intersection with the third coordinate axis computed independently:
            # all rational coordinates z with U^{-1} term(z) integral.
            equations=U.inv()*term(eye(n))
            from sympy import ilcm
            den=int(ilcm(*[z.q for z in equations]))
            if den==1: got=eye(n)
            else:
                dual=submodule((den*equations).T.applyfunc(int),den)
                got=hermite_normal_form((den*dual.inv().T).applyfunc(int))
                assert integral(den*dual.inv().T)
            assert got==want
            for q in [qt,alt,f[1],f[2],qt+g[2],qt+3*g[2],2*qt,3*qt,5*qt,7*qt]:
                assert integral(coord(U,term(q)))==integral(coord(want,q))
                checks+=1
        digit=rank_increase(uf,term(qt),m)
        assert digit==(3//gcd(3,s) if m%3==0 else 1)
        cases+=1
print(f"{cases} exact native-coefficient fixture/modulus pairs; {2*cases} independently eliminated pure-terminal preimage lattices.")
print(f"{checks} literal ambient membership tests; {cases} actual target-image quotient orders, including killed mod-3 shears.")
print(f"{inertia} positive-form shear-defect rank checks on the determinant-one shear; Gaussian leakage comes from AP27AV, not these fixtures.")
from itertools import combinations
axes=[Matrix([1,0]),Matrix([0,1]),Matrix([1,1])]
scalarQ=Matrix([[2,-1],[-1,2]])
rad=0
for i,j in combinations(range(3),2):
    V=coljoin([axes[i],axes[j]]); Q=V.T*scalarQ*V
    a,b=Q[0,0],Q[0,1]
    assert b!=0
    for s in [-2,-1,0,1,2]:
        E=diag(0,0,0,1)
        n0=eye(d)[:,2]*eye(d)[:,3].T
        F=(eye(d)+s*n0)*E*(eye(d)-s*n0)
        assert E*E==E and F*F==F
        for H in [eye(d),eye(d)+Matrix([2,1,-1,3])*Matrix([2,1,-1,3]).T]:
            GP=kron(Q,H); D0=diag(E,F)
            comm=GP*D0-D0.T*GP
            got=(comm*Matrix.vstack(b*eye(d),-a*eye(d)))[:d,:]
            assert got==a*b*H*(E-F)
            assert comm.rank() >= (E-F).rank()
            rad+=1
print(f"{rad} exact product-form radial block-identity checks, across all three native pairs of directions.")
