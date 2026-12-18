#!/usr/bin/env python3
"""Actual nonlinear cutoff and rank-five cheap hull via exact HNF/Smith."""
from itertools import product
from pathlib import Path
from fractions import Fraction as Q
from sympy import (
    Matrix, SparseMatrix as Sp, diag, eye, zeros, kronecker_product as kp,
)
from sympy.matrices.normalforms import hermite_normal_form as hnf
from cp222_noncoprime_branch_marked_budget import Chart, smith, koutput
from check_disjoint_parity_fold_branch_budget import true_line


def xp(p,q,e):
    return Matrix(q,q,lambda i,j:p**((j+e)//q) if i==(j+e)%q else 0)


def phase_rank_matrices():
    src=Path(__file__).parent.parent / "price-followup/check_paired_bipolar_rank_five_detector.py"
    if not src.exists():
        src=Path(__file__).parent / "check_paired_bipolar_rank_five_detector.py"
    # Load only the literal CP paired matrices and their basic checks.
    ns={}
    exec(src.read_text().split("def snf")[0],ns)
    F,H,C,Z,R=tuple(ns[i] for i in ('F','H','C','Z','R'))
    actions=(kp(C,diag(R,C)),kp(H,diag(Z,H)),F,F.inv())
    return ns,actions


def closure():
    ns,acts=phase_rank_matrices()
    seeds=([5,6,7,9],[0,1,2,4,8],[3])
    mats=[]
    rounds=[]
    for group in seeds:
        V=eye(10)[:,group]
        ticks=0
        while True:
            K=hnf(Matrix.hstack(V,*(a*V for a in acts)))
            if K==hnf(V):
                break
            V=K;ticks+=1
        mats.append(K);rounds.append(ticks)
    assert rounds==[1,1,2]
    A,B,C=mats
    ell=zeros(1,10);ell[0,4],ell[0,8]=1,-1
    r=Matrix([[1,-2,1,0,0,1,1,-2,0,0]])
    assert set(ell*A) and all(t%3==0 for t in ell*A) and abs(A.det())==3
    assert B==eye(10)
    assert ell*C==zeros(1,8) and r*C==zeros(1,8) and smith(C)==[1]*8
    U=Matrix.hstack(C,eye(10)[:,0],eye(10)[:,4])
    assert abs(U.det())==1
    return ns,mats,U


def vp(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k


def sectors(mats,p,N,d,a):
    grades=(1,1,1,2,1,0,0,0,1,0)
    n=d*N
    c2=a*(d-a);ast=min(a,d-a);c3=ast*(2*d-3*ast)
    total=0
    for j in range(d):
        starts=[(j+i*a)%d for i in range(3)]
        old=diag(*(xp(p,n,starts[g]) for g in grades))
        # independent old weighted Cartesian orbit generation, then HNF.
        new=hnf(Matrix.hstack(*(kp(A,xp(p,n,e)) for A,e in zip(mats,starts))))
        inv=new.inv()*old
        assert all(z.q==1 for z in inv)
        spec=smith(inv)
        assert all(vp(z,p)<=1 for z in spec)
        m1=min(starts[:2]);m2=min(starts)
        m3=starts[1] if p==3 else m1
        e=4*starts[0]+5*starts[1]+starts[2]-8*m2-m1-m3
        assert sum(vp(z,p) for z in spec)==e
        total+=e
    assert total==8*c3+(1 if p==3 else 2)*c2
    return d


def dual(ns,U,p,d,a):
    q=d
    es=(0,a,2*a)
    dia=lambda es:min(max((j+e)%d for e in es) for j in range(d))
    da=dia(es[:2]);db=dia(es)
    basis=U.inv().T
    # True dual coefficient powers after selecting branch. Both phase
    # polarities are applied to this inherited image, never to a free reset.
    H=diag(*(xp(p,q,b) for b in [db]*8+[da,0 if p==3 else da]))
    phase=ns['F']
    for Tobs in (ns['dual_full'],ns['dual_full']*phase.inv().T):
        R=Tobs*basis
        assert smith(R[:,:8])==[1,1]
        assert list(R[:,8])==[1,1] and list(R[:,9])==[-1,-1]
        pair=hnf(kp(R,eye(q))*H)
        assert smith(pair)==smith(diag(xp(p,q,0 if p==3 else da),xp(p,q,db)))
    return 2


def ninth():
    g=((3,0,0),(0,-2,1),(0,1,1))
    # Exact signed value certificates: R = alpha J+lambda g with
    # 3/8<alpha<1/2, alpha<lambda<3/4, lambda<3 alpha.
    assert 5**5>2**11 and 5<8
    assert Q(8,15)<Q(9,16)
    assert Q(1,2)+Q(27,256)+Q(3,8)==Q(251,256)
    high=[];bottom=[]
    for a,b in product(range(3),repeat=2):
        J=2*(a+b-2);v=g[a][b]
        if (J,v) in ((2,1),(4,1)):
            high.append((a,b))
        if v==-2:
            bottom.append((a,b))
        for moved in (0,1):
            t=(a,b)
            if t[moved]==1 and t[1-moved] in (0,2):
                new=list(t);new[moved]+=1
                assert g[t[0]][t[1]]==g[new[0]][new[1]]
    assert high==[(1,2),(2,1),(2,2)] and bottom==[(1,1)]
    # An actual cross color joins each old double-middle row to a unary
    # zero row outside its support; the high cut has two supported colors.
    W=list(product((0,1), repeat=4))
    hi={i for i,w in enumerate(W) if (sum(w[:2]),sum(w[2:])) in high}
    assert len(hi)==5 and all(any((i^e) not in hi for e in (3,12)) for i in hi)
    return 1


def old_q(k):
    m=3*2**k
    C=Chart(m,1,4,6,1)
    row=Sp.hstack(C.mult(0,3),-C.mult(2,0))
    R=Sp.hstack(C.branch(),Sp.zeros(12,C.r))
    V=koutput(R,row)
    assert hnf(V)==hnf(C.branchpower(6))
    assert smith(V)==[1]*6+[m]*6
    pre_graph_read=2*V
    assert smith(pre_graph_read)==[2]*6+[2*m]*6
    # The true branch-first nonlinear high block has both old middle axes;
    # after choosing the graph it reads a primitive line in its old degree.
    assert smith(C.branch())==[1]*12
    return 1


def actual_bottom():
    # d=7, U^7=6, nonlinear lowest grade is entire double middle.
    C=Chart(6,1,7,7,0)
    A=true_line(C,(0,3,3,6))
    B=true_line(C,(0,3))
    assert hnf(A)==hnf(C.branchpower(4))
    assert hnf(B)==hnf(C.branchpower(3))
    assert smith(A)==[1]*3+[6]*4
    assert smith(C.branchpower(6))==[1]+[6]*6
    return 1


if __name__=="__main__":
    ns,mats,U=closure()
    print("Three actual rank-five integer orbit closures certified")
    print(sum(sectors(mats,p,N,d,a) for p,N,(d,a) in
              product((2,3,5),(1,2),((3,1),(7,3),(8,2)))),
          "native paired phase sector HNF and Smith profiles")
    print(sum(dual(ns,U,p,d,a) for p,(d,a) in product((2,3,5),((7,3),(4,1)))),
          "actual paired primal/dual receiver saturation controls")
    print(ninth(),"exact nonlinear grade and supported unary-word certificate")
    print(sum(old_q(k) for k in (1,2,3,7,10)),"true nonlinear high q-section mixed 2/3 Smith checks")
    print(actual_bottom(),"original saturated product on the actual lowest nonlinear grade")
