#!/usr/bin/env python3
"""Actual stationary detector and graph orbit checks, including old dual kernels."""
from itertools import product
from sympy import Matrix, SparseMatrix as Sp, diag, eye, zeros, kronecker_product
from sympy.matrices.normalforms import hermite_normal_form as hnf
from cp222_noncoprime_branch_marked_budget import Chart, smith, koutput
from check_disjoint_parity_fold_branch_budget import gaps, true_line, true_hyper


def v(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k


def both_anchor():
    t0=Matrix([[-1,1],[0,1]])
    t1=Matrix([[1,0],[1,-1]])
    norm=lambda m,p:tuple(int(c)%p for c in m)
    count=0
    for p in (2,3,5,7):
        central=common=0
        for abcd in product(range(p),repeat=4):
            q=Matrix(2,2,abcd)
            if any(norm(q*t0-t0*q,p)):
                continue
            P,Q=abcd[:2]
            assert norm(q,p)==norm(Matrix([[P,Q],[0,P+2*Q]]),p)
            central+=1
            if not any(norm(q*t1-t1*q,p)):
                assert norm(q,p)==norm(P*eye(2),p)
                common+=1
        assert central==p*p and common==p
        for rs in product(range(p),repeat=2):
            q=Matrix(rs)
            assert (not any(norm(t0*q-q,p)) and not any(norm(t1*q-q,p))) == (
                  rs[1]==2*rs[0]%p and 3*rs[0]%p==0)
            assert not any(norm(q.T*t0-q.T,p)) and not any(
                       norm(q.T*t1-q.T,p)) if rs==(0,0) else any(
                       norm(q.T*t0-q.T,p)) or any(norm(q.T*t1-q.T,p))
        count+=central
    return count


def path_hyper(C,e,K):
    tree,_=gaps(C.d,e)
    columns=[]
    for i,j,w in tree:
        M=C.branchpower(C.M*C.L*(w+K))
        columns.append(Sp.vstack(*(M if k==i else -M if k==j else zeros(C.Q)
                                   for k in range(4))))
    return hnf(Sp.hstack(*columns))


def section(p,d,M,L,a,b,K,normal_audit):
    C=Chart(p,1,d*M,d*L,0)
    e=(0,b,a,a+b)
    raw=path_hyper(C,e,K)
    if normal_audit:
        # The true pre-selection signed-sum hyperplane (sign conjugate
        # handled below), independently reproduced from actual kernels.
        r=true_hyper(C,e,K)
        lifted=Matrix.vstack(r,-(r[:C.Q,:]+r[C.Q:2*C.Q,:]+r[2*C.Q:,:]))
        assert hnf(lifted)==raw
    I=eye(C.Q);O=zeros(C.Q)
    s=Sp.diag(I,-I,-I,I)
    raw=s*raw
    # Folded B=q section (x,x,y,y); obtain its actual inherited source first.
    projector=Sp.vstack(Sp.hstack(I,-I,O,O),Sp.hstack(O,O,I,-I))
    read=Sp.vstack(Sp.hstack(I,O,O,O),Sp.hstack(O,O,I,O))
    H=koutput(read*raw,projector*raw)
    F=Sp.vstack(Sp.hstack(O,I),Sp.hstack(O,2*I))
    J=hnf(Matrix.hstack(H,F*H))
    def line(weight,sign):
        P=C.branchpower(weight*M*L)
        return Sp.vstack(P,sign*P)
    def full(weight):
        return Sp.diag(C.branchpower(weight*M*L),C.branchpower(weight*M*L))
    if (a,b)==(3,3):
        expect,won=hnf(Sp.hstack(line(5,-1),full(7))),(7 if p==3 else 5)
    else:
        expect,won=hnf(Sp.hstack(line(6,1),full(8))),6
    assert H==expect
    assert J==hnf(Sp.hstack(line(5 if (a,b)==(3,3) else 6,
                              -1 if (a,b)==(3,3) else 1),full(won)))
    hv=sorted(v(z,p) for z in smith(H))
    jv=sorted(v(z,p) for z in smith(J))
    assert max(hv+jv)<=2
    for depth in (1,2,3):
        gap=sum(max(depth-j,0) for j in jv)-sum(max(depth-h,0) for h in hv)
        assert gap==(0 if (a,b)==(3,3) and p==3 else 2*M*L)
    return 1


def beal():
    I=eye(16)
    B=Matrix.hstack(*(I[:,t]-I[:,t^12]-I[:,t^10]+I[:,t^6]for t in range(4)))
    def raw(g):
        return Matrix.hstack(*(I[:,w]+I[:,w^g] for w in range(16)if w<w^g)).T
    G,H,F=map(raw,(12,10,6))
    S=eye(4); S[2,2]=S[1,2]=-1
    T=kronecker_product(diag(1,-1,-1,1)*S,eye(4))
    S=kronecker_product(S,eye(4))
    early=Matrix.vstack(G,H)
    assert early*B==zeros(16,4)
    for act,c in ((I,2),(S,3),(T,1)):
        assert smith(F*act*B)==[c]*4
    for m in (G,H,early):
        assert smith(m*T*B)==[3]*4
    assert smith(Matrix.vstack(early,F)*T*B)==[1]*4
    assert early*T.inv()*T*B==zeros(16,4)
    assert smith(F*T.inv()*T*B)==[2]*4
    m=early*T*B
    n=F*T*B
    assert all(c%3==0 for c in m)
    assert len({tuple((n*Matrix(z)).applyfunc(lambda q:q%3))
                for z in product(range(3),repeat=4)})==81
    return 1


def observer(p,d,M,L,a):
    C=Chart(p,1,d*M,d*L,0)
    X,Y=C.mult(a*M,0),C.mult(0,a*L)
    B=C.branch(); O=zeros(Q:=C.Q,C.r)
    src=Sp.hstack(-2*X,Y)
    cov=Sp.hstack(Y,2*X)
    plus_self=koutput(Sp.hstack(B,O),src)
    plus_stationary=koutput(Sp.hstack(O,B),src)
    minus_stationary=koutput(Sp.hstack(B,O),cov)
    delta=min(a,d-a)*M*L
    def psmith(m):
        return sorted(v(z,p) for z in smith(m))
    if p==2:
        assert psmith(plus_self)==[0]*Q
        assert psmith(plus_stationary)==[1]*Q
        assert psmith(minus_stationary)==[1]*Q
    else:
        expect=[0]*(Q-delta)+[1]*delta
        assert psmith(plus_self)==psmith(plus_stationary)==psmith(minus_stationary)==expect
    # Minimal invariant S+Sq ambient ideal, independently generate both
    # sectors and compare the old inclusion via companion X-multiplication.
    q=1; NN=d
    total=0
    for j in range(d):
        from check_cyclotomic_six_native_branch_repair import root_matrix
        u=root_matrix(p,NN,j)
        w=root_matrix(p,NN,(j-a)%d)
        Xh=hnf(Matrix.hstack(u,w))
        total+=sum(v(z,p) for z in smith(Xh.inv()*u))*M*L
    assert total==M*L*a*(d-a)
    return 1


def paired_global():
    p,d=3,7
    C=Chart(p,1,d,d,0)
    B=true_line(C,(0,3,3,6))
    D=true_line(C,(0,-3,-3,-6))
    def ring_mul(u,v):
        out=zeros(d,1)
        for i,j in product(range(d),repeat=2):
            q,k=divmod(i+j,d)
            out[k]+=u[i]*v[j]*p**q
        return out
    values=Matrix.hstack(*(4*ring_mul(B[:,i],D[:,j]) for i,j in product(range(d),repeat=2)))
    assert hnf(values)==hnf(4*C.branchpower(8))
    assert max(v(z,p) for z in smith(values))==2
    assert max(v(z,p) for z in smith(B))==max(v(z,p) for z in smith(D))==1
    return 1


if __name__=="__main__":
    print(both_anchor(),"actual one/two-anchor finite-ring commutants")
    print(sum(section(p,d,M,L,a,b,K,check) for p,(d,M,L,a,b,K,check) in
              product((2,3,5),((7,1,1,3,3,4,True),(11,1,1,1,4,5,True),
                                (11,2,3,1,4,5,False)))),
          "stationary source spectrum and exact folded section image/depth tests")
    print(beal(),"actual transported/stationary Beal orbit spectrum and phantom kernel")
    print(sum(observer(p,d,M,L,a) for p,(d,M,L,a) in
              product((2,3,5),((2,1,1,1),(3,1,1,1),(7,1,1,3),(4,2,3,1)))),
          "actual integral stationary source/dual read and least ambient enlargement")
    print(paired_global(),"actual two-sided old matching-character value ideal")
