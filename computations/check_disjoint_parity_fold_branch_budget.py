#!/usr/bin/env python3
"""True folded parity products: old graph kernels and exact selected images."""
from collections import Counter
from itertools import product
from sympy import Matrix, SparseMatrix as Sp, eye, zeros, kronecker_product
from sympy.matrices.normalforms import hermite_normal_form as hnf
from cp222_noncoprime_branch_marked_budget import Chart, smith, koutput


def gaps(d,es):
    ordered=sorted((e%d,j) for j,e in enumerate(es))
    circ=[(ordered[(i+1)%len(es)][0]-value)%d
          for i,(value,j) in enumerate(ordered)]
    # If all slots coincide, the wrap gap is d rather than 0.
    if sum(circ)==0:
        circ[-1]=d
    assert sum(circ)==d
    maxgap=max(range(len(es)),key=circ.__getitem__)
    tree=[(ordered[i][1],ordered[(i+1)%len(es)][1],v)
          for i,v in enumerate(circ) if i!=maxgap]
    return tree,d-max(circ)


def powers(C,e):  # polynomial representatives of ratio-multiplied terms
    return C.mult((C.d-1-e)*C.M,e*C.L)


def true_line(C,es,K=0):
    d=C.d
    q=Sp(C.branchpower(K*C.M*C.L)*C.branch())
    n=len(es)
    constraint=[]
    for i,e in enumerate(es[1:],1):
        e%=d
        row=[Sp.zeros(C.r,C.r) for _ in es]
        row[0]=-C.mult(0,e*C.L)
        row[i]=C.mult(e*C.M,0)
        constraint.append(Sp.hstack(*row))
    selector=Sp.hstack(q,*[Sp.zeros(C.Q,C.r) for _ in es[1:]])
    return koutput(selector,Sp.vstack(*constraint))


def true_hyper(C,es,K=0):
    d=C.d
    n=len(es)
    q=Sp(C.branchpower(K*C.M*C.L)*C.branch())
    read=Sp.diag(*([q]*(n-1)))
    read=Sp.hstack(read,Sp.zeros((n-1)*C.Q,C.r))
    return koutput(read,Sp.hstack(*(powers(C,e%d) for e in es)))


def phase_test(p,N,d,M,L,a,b,K):
    C=Chart(p,N,d*M,d*L,0)
    es=(0,a,b,a+b)
    tree,h=gaps(d,es)
    scale=M*L
    line=true_line(C,es,K)
    expect=C.branchpower((K+h)*scale)
    assert hnf(line)==hnf(expect)
    dual=true_line(C,tuple(-v for v in es),K)
    assert hnf(dual)==hnf(expect)
    A=true_hyper(C,es,K)
    shape=[]
    for i,j,z in tree:
        v=C.branchpower((K+z)*scale)
        shape.append(Sp.vstack(*(v if k==i else -v if k==j else Sp.zeros(C.Q,C.Q)
                                  for k in range(3))))
    assert hnf(A)==hnf(Sp.hstack(*shape))
    exp=sorted(v for _,_,g in tree for v in smith(C.branchpower((K+g)*scale)))
    assert smith(A)==exp
    assert smith(line)==smith(expect)
    ha=gaps(d,(0,a))[1]; hb=gaps(d,(0,b))[1]
    la,lb=true_line(C,(0,a)),true_line(C,(0,b))
    assert hnf(la)==hnf(C.branchpower(ha*scale))
    assert hnf(lb)==hnf(C.branchpower(hb*scale))
    assert h<=ha+hb
    if d==7 and a==b==3:
        assert (h,ha+hb)==(4,6)
        assert sorted(z for _,_,z in tree)==[0,1,3]
        if K==4 and M==L==N==1:
            assert max(smith(expect))==p**2 and max(smith(A))==p
    # True rank-normalized full-block thresholds, including the two singly
    # middle blocks and regular baseline axes of the literal product.
    top=Sp.diag(C.branchpower(K*scale),
                C.branchpower((K+ha)*scale), C.branchpower((K+hb)*scale),line)
    mid=Sp.diag(*([C.branchpower(K*scale)]*7),
                C.branchpower((K+ha)*scale), C.branchpower((K+hb)*scale),A)
    for mark,rank in ((top,4),(mid,12)):
        assert mark.rows==rank*C.Q
        l=sum(sum(x%(p**r)==0 for r in range(1,4)) for x in smith(mark))
        assert l==scale*(rank*K+ha+hb+h)
    return 1


def coarse():
    # The two synchronized A-middle sources share index 0 and complementary
    # word 00. Four targets are in the same actual A++ cell at distinct
    # occurrence indices. These are precisely a CP276 mirrored packet pair.
    coordinates=[(1,0),(2,0),(3,1),(3,2),(3,3),(3,4)]
    def labels(v):
        w,j=v
        return (((w&1)^((w>>1)&1)),(((w>>2)&1)^((w>>3)&1)),j)
    out=sorted(set(map(labels,coordinates)))
    C=Matrix(len(out),len(coordinates),
             lambda k,j:int(out[k]==labels(coordinates[j])))
    v=Matrix([1,-1,0,0,0,0])
    assert C*v==zeros(C.rows,1)
    n=0
    for c,c1,a,b in product((0,1),(0,1),(0,1),(0,1)):
        if not(c or c1):
            continue
        T=zeros(6)
        T[2+a,0]=c
        T[4+b,1]=c1
        assert T*T==zeros(6)
        U=eye(6)+T
        w=C*U*v
        assert any(abs(z)==1 for z in w)
        idx=next(j for j,z in enumerate(w) if z)
        f=C.T[:,idx]
        assert (U.T*f).dot(v)==w[idx]!=0
        # The typed augmented observation, using original source ports.
        P=Matrix([[1,0,0,0,0,0],[0,1,0,0,0,0]])
        A=Matrix.vstack(C,P)
        J=Matrix.hstack(zeros(2,C.rows),eye(2))
        D=eye(A.rows)+A*T[:,:2]*J
        assert D*A==A*U and (D-eye(A.rows))**2==zeros(A.rows)
        n+=1
    F=Matrix([[1,1],[1,0]])
    G=kronecker_product(F,F)
    assert abs(G.det())==1 and G.T*G.inv().T==eye(4)
    return n


def high_projection():
    # Middle mirror sources, then their two independent ++ high targets.
    high=Matrix([[1,0,0],[1,0,0],[0,1,0],[0,0,1]])
    T=Matrix([[0,0,0,0],[0,0,0,0],[1,0,0,0],[0,1,0,0]])
    assert T*high[:,0]==high[:,1]+high[:,2]
    n=0
    for p in (2,3,5,7):
        for v in product(range(p),repeat=4):
            if (v[0]-v[1])%p==0:
                continue
            c=Matrix(v)
            assert any(q%p for q in T*c)
            B=Matrix.hstack(high,c)
            assert int(B.det())%p!=0
            Bt=B.applyfunc(int)
            inv=Bt.inv_mod(p)
            proj=Bt*Matrix.diag(1,1,1,0)*inv
            assert any(int(x)%p for x in proj*T-T*proj)
            n+=1
    return n


def weights():
    n=0
    for d in range(2,35):
        for a,b in product(range(d),repeat=2):
            es=(0,a,b,(a+b)%d)
            tree,s=gaps(d,es)
            assert s==min(max((j+v)%d for v in es) for j in range(d))
            assert s==sum(g for _,_,g in tree)
            assert s<=min(a,d-a)+min(b,d-b)
            for i,j in product(range(4),repeat=2):
                lim=min((es[i]-es[j])%d,(es[j]-es[i])%d)
                reached={i}
                for _ in range(3):
                    for u,v,g in tree:
                        if g<=lim and (u in reached or v in reached):
                            reached.update((u,v))
                assert j in reached
            n+=1
    return n



def external(p,d,K,a,b):
    # The actual full pair folded basis in word order --,-+,+-,++.
    I=eye(4)
    pair=Matrix.hstack(I[:,0], I[:,1], I[:,1]+I[:,2], I[:,3])
    G=kronecker_product(pair,pair)
    assert abs(G.det())==1
    # In each pair the low positions are -- and the independent middle low.
    top=[4*i+j for i in (2,3) for j in (2,3)]
    mid=[4*i+j for i,j in product(range(4),repeat=2) if i>=2 or j>=2]
    # Replace the three double-middle midpoint columns by weighted-tree
    # generators in true word coordinates. Use signed annihilator of graph:
    # v00-v01-v10+v11=0, ordered on components (-+,+-).
    tree,delta=gaps(d,(0,a,b,a+b))
    double=[5,6,9,10]
    v=[]
    for i,j,g in tree:
        col=zeros(16,1)
        col[double[i],0]=(-1)**((i//2)+(i%2))
        col[double[j],0]=-(-1)**((j//2)+(j%2))
        v.append((col,K+g))
    wa=gaps(d,(0,a))[1]; wb=gaps(d,(0,b))[1]
    core=[]
    for i,j in product(range(4),repeat=2):
        if not (i>=2 or j>=2) or (i in (1,2) and j in (1,2)): continue
        extra=wa if (i,j)==(2,0) else wb if (i,j)==(0,2) else 0
        core.append((G[:,4*i+j],K+extra))
    core+=v
    F=Matrix.hstack(*(u for u,k in core))
    assert hnf(F)==hnf(G[:,mid])
    R=[]
    for e in (3,5,6,9,10,12):
        for w in range(16):
            if w<(w^e):
                row=[0]*16
                row[w]=row[w^e]=1
                R.append(row)
    R=Matrix(R)
    assert smith(R*G[:,top])==[1]*4
    assert smith(R*F)==[1]*11+[2]
    odd=Matrix([int(i.bit_count()%2==1) for i in range(16)])
    out=F.gauss_jordan_solve(odd)[0]
    assert all(c in (0,1) for c in out) and sum(out)==4
    m=max(k for j,(u,k) in enumerate(core) if out[j])
    assert m==K+max(wa,wb)
    from check_cyclotomic_six_native_branch_repair import root_matrix
    # Actual matrix of old-to-output over A.  Literal expanded root
    # multiplication with the original integer graph read, no Smith model.
    C=Matrix.hstack(*(kronecker_product(R*u, root_matrix(p,d,k)) for u,k in core))
    ex=[]
    for u,k in core:
        ex.extend(smith(root_matrix(p,d,k)))
    # Exact expected Smith with one mutated native exponent, not one
    # additional direct-sum 2. At odd p the extra integer 2 is a unit.
    if p==2:
        for i in smith(root_matrix(p,d,m)):
            ex.remove(i)
        ex.extend(smith(root_matrix(p,d,m+d)))
    def plocal(x):
        n=1
        while x%p==0:
            x//=p; n*=p
        return n
    assert sorted(map(plocal,smith(C)))==sorted(ex)
    pin=zeros(1,16); pin[0,1]=1
    R1=Matrix.vstack(R,pin)
    assert smith(R1*F)==[1]*12
    C1=Matrix.hstack(*(kronecker_product(R1*u,root_matrix(p,d,k)) for u,k in core))
    assert sorted(map(plocal,smith(C1)))==sorted(v for u,k in core for v in smith(root_matrix(p,d,k)))
    if (p,d,K,a,b)==(2,7,6,3,3):
        assert sorted(map(plocal,smith(C))).count(8)==2
    return 1


if __name__=="__main__":
    cases=[(p,1,d,M,L,a,b,K) for p,(d,M,L,a,b,K) in product((2,3,5),(
        (2,1,1,1,1,0),(3,1,1,1,1,1),(4,1,1,1,-1,2),(4,1,1,0,2,1),
        (5,1,1,2,0,2),(7,1,1,3,3,0),(7,1,1,3,3,4),(2,2,3,1,0,0),
    ))]
    print(sum(phase_test(*v) for v in cases),
          "true product top, hyperplane, dual and full-threshold integer Smith checks")
    print(coarse(),"actual mirrored source/target coarse fold and typed port cases")
    print(weights(),"exact circular-gap, kernel-path and intrinsic budget identities")
    print(high_projection(),"all actual folded high projection complement obstructions modulo small primes")
    print(sum(external(*v) for v in ((2,7,6,3,3),(2,7,4,3,3),(3,7,6,3,3),(2,3,1,1,0),(2,2,0,0,0))),
          "whole CP276 external integer graph Smith, odd-port removal, and mixed dyadic depth checks")
