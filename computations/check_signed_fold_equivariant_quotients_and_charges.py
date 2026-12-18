#!/usr/bin/env python3
"""Actual CP283 quotient, signed-chart closure and native mixed 2/3 Smith."""
from itertools import product, permutations
from sympy import (
    Matrix, SparseMatrix as Sp, diag, eye, zeros, kronecker_product,
)
from sympy.matrices.normalforms import hermite_normal_form as hnf
from cp222_noncoprime_branch_marked_budget import Chart, smith, koutput

I=eye(2)
S=Matrix([[0,1],[1,0]])
R=Matrix([[0,-1],[1,-1]])
T=Matrix([[-1,1],[0,1]])
Z=diag(1,-1,-1,1)


def tensor(a,b):
    return kronecker_product(a,b)


def extend(a):
    return diag(1,a,1)


def rep(p):
    rays=(Matrix([1,0]),Matrix([0,1]),Matrix([-1,-1]))
    return Matrix.hstack(rays[p[0]],rays[p[1]])


def signs(p):
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))


def quotient_and_groups():
    F=Matrix([[1,0,-1],[0,1,-1]])
    aug=Matrix([[1,0],[0,1],[-1,-1]])
    X=F*aug
    assert smith(X)==[1,3] and smith(tensor(X,X))==[1,3,3,9]
    assert F*Matrix([1,1,1])==zeros(2,1) and smith(tensor(F,F))==[1]*4
    s0,s1=(Matrix([[1,0],[0,1],[0,0]]),Matrix([[1,-1],[0,0],[0,-1]]))
    assert F*s0==F*s1==I
    E=Matrix([[1,1],[1,-1]])
    assert smith(E)==[1,2] and smith(tensor(E,E))==[1,2,2,4]
    assert S*R*S==R.inv() and R*R+R+I==zeros(2)
    J=I+2*R
    assert J*R==R*J and J*S==-S*J and J**2==-3*I
    assert smith(J)==[1,3] and smith(tensor(J,J))==[1,3,3,9]
    assert abs(Matrix.hstack(*(Matrix(list(a)) for a in (I,S,R,S*R))).det())==3
    assert T== -rep((0,2,1)) and T*T==I
    assert Matrix([[1,1],[0,1]])**2==Matrix([[1,2],[0,1]])
    orth=tuple(permutations(range(3)))
    swap=Matrix(16,16,lambda i,j:int(i==(j%4)*4+j//4))
    id4=eye(4)
    T0,T1=tensor(extend(T),id4),tensor(id4,extend(T))
    charts=(eye(16),T0,T1,T0*T1)
    n=0
    for A,B,C in product(charts,repeat=3):
        assert (C*B.inv())*(B*A.inv())==C*A.inv()
        n+=1
    original=set()
    signed=set()
    joint=set()
    for p,q in product(orth,repeat=2):
        ri,rj=rep(p),rep(q)
        U=Matrix(3,3,lambda i,j:int(i==p[j]))
        assert F*U==ri*F and F*(signs(p)*U)==(signs(p)*ri)*F
        for perm in (eye(16),swap):
            original.add(tuple(perm*tensor(extend(ri),extend(rj))))
            signed.add(tuple(perm*tensor(extend(signs(p)*ri),extend(signs(q)*rj))))
            for a,b in product((-1,1),repeat=2):
                joint.add(tuple(perm*tensor(extend(a*ri),extend(b*rj))))
    assert tuple(map(len,(original,signed,joint)))==(72,72,288)
    assert tuple(T0) not in original and tuple(T0) in signed
    assert {tuple(i%2 for i in A) for A in original}=={tuple(i%2 for i in A) for A in signed}
    return n,len(joint)


def mcols(G):
    E=eye(16)
    return Matrix.hstack(*(E[:,w]+E[:,w^g] for g in G for w in range(16) if w<w^g))


def close(source,operators):
    H=hnf(source)
    for it in range(16):
        K=hnf(Matrix.hstack(H,*(A.T*H for A in operators)))
        if K==H:
            return H
        H=K
    raise AssertionError("nonterminal orbit closure")


def graph_profiles():
    swap=Matrix(16,16,lambda i,j:int(i==(j%4)*4+j//4))
    id4=eye(4)
    base=[tensor(extend(R),id4),tensor(id4,extend(R)),swap]
    old=base+[tensor(extend(S),id4),tensor(id4,extend(S))]
    sign=base+[tensor(extend(-S),id4),tensor(id4,extend(-S))]
    both=old+[tensor(Z,id4),tensor(id4,Z)]
    # Actual old plus/minus middle and corner selectors; all anchor
    # conjugates follow by applying the same signed and pure generators.
    e=diag(1,0,1,0)
    full=sign+[tensor(e,id4),tensor(id4,e)]
    colors=(3,5,6,9,10,12)
    n=0
    for use in product((False,True),repeat=6):
        G={g for g,y in zip(colors,use) if y}
        if not G:
            continue
        cross=G-{3,12}
        primit=[1]*16
        intr=[1]*12+[3]*3
        assert smith(close(mcols(G),old))==(primit if cross else intr)
        assert smith(close(mcols(G),both))==(primit if cross else intr)
        if cross and (cross<={5,10} or cross<={6,9}):
            expect=[1]*14+[3]*2
        else:
            expect=primit if cross else intr
        assert smith(close(mcols(G),sign))==expect,G
        assert smith(close(mcols(G),full))==primit,G
        n+=1
    return n*4


def rooted(U,Q,n):
    return Matrix(Q,Q,lambda i,j:U**((j+n)//Q) if i==(j+n)%Q else 0)


def primepart(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k


def two_prime():
    # A single global literal branch w^7=6.  Actual old weight ideal matrix
    # for nine selected tags is diagonal; kernel of both augmentation sums
    # found by actual integer HNF, not by inserting the predicted profile.
    p0=6
    d=7
    K=6
    Da=Db=3
    Dab=4
    F=Matrix([[1,0,-1],[0,1,-1]])
    M=Matrix([[1,1,1]])
    rows=Sp.vstack(Sp(tensor(M,eye(3*d))),Sp(tensor(tensor(eye(3),M),eye(d))))
    weights=[K+(Dab if i==j==2 else Da if i==2 else Db if j==2 else 0)
             for i,j in product(range(3),repeat=2)]
    old=Sp.diag(*(rooted(p0,d,k) for k in weights))
    out=Sp(tensor(tensor(F,F),eye(d)))
    actual=koutput(out*old, rows*old)
    diag0=Sp.diag(rooted(p0,d,K),3*rooted(p0,d,K+Db),
                  3*rooted(p0,d,K+Da),9*rooted(p0,d,K+Dab))
    assert smith(actual)==smith(diag0)
    eig=Sp(tensor(tensor(Matrix([[1,1],[1,-1]]),Matrix([[1,1],[1,-1]])),
                  rooted(p0,d,K+Dab)))
    assert smith(eig)==smith(Sp.diag(*(c*rooted(p0,d,K+Dab) for c in (1,2,2,4))))
    assert [max(primepart(x,p) for x in smith(actual)) for p in (2,3)]==[2,4]
    assert [max(primepart(x,p) for x in smith(eig)) for p in (2,3)]==[4,2]
    return 2


def signed_fold_eigen(p,d,M,L,a,b):
    C=Chart(p,1,d*M,d*L,0)
    Q=C.Q
    zero=Sp.zeros(C.Q,C.r)
    p0=C.branch()
    # Actual joint eigenrays of the signed anchor fold on the two middle
    # planes: choose axis (minus) or (1,2) (plus) independently.
    rays=Sp(tensor(Matrix([[1,1],[0,2]]), Matrix([[1,1],[0,2]])))
    es=[0,a,b,a+b]
    parts=[]
    for j in range(4):
        row=[]
        for i in range(1,4):
            e=es[i]%d
            # xi factor source for a live plus component, or xi=0.
            coeff=rays[i,j]
            v=[Sp.zeros(C.r,C.r) for _ in range(4)]
            v[0]=-coeff*C.mult(0,e*L)
            v[i]=C.mult(e*M,0)
            row.append(Sp.hstack(*v))
        sel=Sp.hstack(p0,zero,zero,zero)
        X=koutput(sel,Sp.vstack(*row))
        E=[es[i]%d for i in range(4) if rays[i,j]]
        v=min(max((r+u)%d for u in E) for r in range(d))
        if p==2:
            v=0
        assert hnf(X)==hnf(C.branchpower(v*M*L))
        parts.append(X)
    return len(parts)


if __name__=="__main__":
    print("Signed four-chart exact composition and joint group order:",quotient_and_groups())
    print(graph_profiles(),"actual fixed-color Smith profiles under 72 and signed sheet restrictions")
    print(two_prime(),"global actual tagged augmentation and eigensum native 2/3 mixed-depth checks")
    print(sum(signed_fold_eigen(p,d,M,L,a,b) for p,(d,M,L,a,b) in
              product((2,3,5),((3,1,1,1,1),(4,1,1,1,2),(7,1,1,3,3),(2,2,3,1,0)))),
          "literal signed-fold Cartesian eigenline images")
