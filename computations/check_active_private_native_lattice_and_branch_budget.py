#!/usr/bin/env python3
"""Actual native active-private hull, pre-branch section and prime budgets."""
from itertools import product
from sympy import (
    Matrix, SparseMatrix as Sp, diag, eye, zeros, kronecker_product,
    symbols, linear_eq_to_matrix,
)
from sympy.matrices.normalforms import hermite_normal_form as hnf
from cp222_noncoprime_branch_marked_budget import koutput, smith

T0=Matrix([[-1,1],[0,1]])
T1=Matrix([[1,0],[1,-1]])
SW=Matrix([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])


def xp(p,q,e):
    return Matrix(q,q,lambda i,j:p**((j+e)//q) if i==(j+e)%q else 0)


def elementary(p,Q,c):
    return [1]*(Q-c)+[p]*c


def hull(p,d,a,N):
    n=d*N
    I=eye(n)
    gates=[kronecker_product(kronecker_product(A,A),I) for A in (T0,T1)]
    gates.append(kronecker_product(SW,I))
    basis=Matrix([[1,0,0,0],[0,0,1,1],[0,0,1,0],[0,1,0,0]])
    assert abs(basis.det())==1
    total=0
    for j in range(d):
        old=diag(xp(p,n,(j+2*a)%d),xp(p,n,(j+a)%d),xp(p,n,(j+a)%d),xp(p,n,j))
        H=hnf(old)
        for k in range(8):
            K=hnf(Matrix.hstack(H,*(x*H for x in gates)))
            if H==K:
                break
            H=K
        else:
            raise AssertionError("nonterminal orbit")
        m=min(j,(j+a)%d,(j+2*a)%d)
        model=kronecker_product(basis,I)*diag(*([xp(p,n,m)]*3+[xp(p,n,(j+a)%d)]))
        assert H==hnf(model)
        profile=smith(H.inv()*old)
        k=j+(j+2*a)%d+2*((j+a)%d) - (3*m+(j+a)%d)
        assert profile==elementary(p,4*n,k)
        total+=k
        # The typed private-b receiver's true lattice, before branch.
        P=Matrix.vstack(H[n:2*n,:],H[3*n:4*n,:])
        assert hnf(P)==hnf(diag(xp(p,n,m),xp(p,n,m)))
    a0=min(a,d-a)
    assert total==3*a0*(2*d-3*a0)
    return d


def spectrum():
    vars=symbols('a:16')
    Q=Matrix(4,4,vars)
    equations=[]
    for T in (T0,T1):
        R=kronecker_product(T,T)
        equations+=list(Q*R-R*Q)
    N,b=linear_eq_to_matrix(equations,vars)
    assert smith(N)==[1]*13
    u,v,w=symbols('u v w')
    P=Matrix([[u,v,v,-2*v],[-v,w,u-w+3*v,-v],
              [-v,u-w+3*v,w,-v],[-2*v,v,v,u]])
    assert N*Matrix(list(P))==zeros(N.rows,1)
    assert (P.subs(v,0).det()-u**3*(2*w-u)).expand()==0
    for p,want in ((2,False),(3,False),(5,True),(7,True)):
        poss=[(u,w) for u,w in product(range(p),repeat=2)
              if all(t%p for t in (w,u,u-w,2*w-u))]
        assert bool(poss)==want
    G=Matrix([[0,1],[1,1]])
    assert G*G-G==eye(2) and all(abs(B.det())==1 for B in (G,eye(2)+G,eye(2)-G))
    assert all(not any((x*x-x-1)%p==0 for x in range(p)) for p in (2,3))
    return 4


def old_section(p,d,bA,bB,K,counter=False):
    """Integer coefficient-sector generators over E; exact folded section."""
    e=(0,bB,bA,bA+bB)
    # Here gcd(d,b_A,b_B)=1, and each orbit sector can be brought to
    # coefficient sector zero by the actual integral unit in E.
    assert __import__('math').gcd(d,bA,bB)==1
    scalar_ranks=[]
    I=eye(d);Z=zeros(d)
    source=[]
    for j in range(d):
        ex=[(j-t)%d for t in e]
        perm=sorted(range(4),key=ex.__getitem__)
        k=perm[0]
        for l in perm[1:]:
            m=xp(p,d,ex[l]+K)
            V=Sp.vstack(*(m if i==l else -m if i==k else Z for i in range(4)))
            source.append(V)
    # Signed physical hyperplane and true folded B-q section, then read
    # actual A word coordinates. No recomputation of the plane.
    H=diag(I,-I,-I,I)*hnf(Sp.hstack(*source))
    con=Sp.vstack(Sp.hstack(I,-I,Z,Z),Sp.hstack(Z,Z,I,-I))
    read=Sp.vstack(Sp.hstack(I,Z,Z,Z),Sp.hstack(Z,Z,I,Z))
    J=koutput(read*H,con*H)
    want=diag(xp(p,d,7),xp(p,d,7)) if counter else Sp.hstack(Sp.vstack(xp(p,d,5),-xp(p,d,5)),diag(xp(p,d,7),xp(p,d,7)))
    assert hnf(J)==hnf(want)
    return J


def observed():
    # One common global scalar order U^7=6 and a quadratic minimal
    # coefficient. Actual old section constructed sectorwise first.
    p,d=6,7
    J=old_section(p,d,3,3,4)
    G=Matrix([[0,1],[1,1]])
    D=eye(d)
    I2=eye(2)
    I=eye(2*d);O=zeros(2*d)
    b=kronecker_product(G,D)
    # A-source presented in coefficient-rank two, one copy per active
    # private basis label. Fixed receiver b uses the two listed matrices.
    U=kronecker_product(I2,J)
    perm=Matrix(4*d,4*d,lambda i,j:int(i==(j//(2*d))*d+(j//d%2)*(2*d)+j%d))
    U=perm*U
    r0=Sp.vstack(Sp.hstack(O,b),Sp.hstack(O,O))
    r1=diag(I,I+b)
    active=Sp.hstack(r0*U,r1*U)
    assert smith(active)==smith(Sp.diag(*(xp(p,d,5) for i in range(4))))
    proj=diag(*(xp(p,d,w) for w in (4,4,5,5)))
    assert hnf(Sp.hstack(r0*proj,r1*proj))==hnf(proj)
    F=eye(8)+kronecker_product(SW,G)
    assert abs(F.det())==1
    assert smith(old_section(p,d,2,3,5,True))==[6]*(2*d)
    return 2


if __name__=="__main__":
    cases=((2,2,1,1),(3,3,1,1),(5,4,1,1),(2,4,2,1),(3,5,2,1),
           (2,7,3,1),(3,7,4,1),(5,7,1,1),(3,3,2,2),(2,4,1,2))
    print(sum(hull(*v) for v in cases),"least actual native diagonal-hull sectors with typed read")
    print(spectrum(),"local minimal coefficient spectra (2,3,5,7)")
    print(observed(),"true pre-branch old marked section and global active cure U^7=6")
