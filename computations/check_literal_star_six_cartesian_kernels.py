#!/usr/bin/env python3
"""True CP-262/all-six rank-three flag kernels and branch Smith comparisons.

Requires SymPy and the adjacent cp222_noncoprime_branch_marked_budget.py
for the shared literal two-root monomial matrices and integer HNF routine.
"""
from itertools import combinations, product
from math import prod
from sympy import (Matrix, SparseMatrix as Sp, eye, zeros, kronecker_product,
                   Poly, Symbol, cyclotomic_poly, rem)
from sympy.matrices.normalforms import hermite_normal_form as hnf
from cp222_noncoprime_branch_marked_budget import Chart, koutput, smith


def rel(old,new,p,loss):
    a,b=hnf(old),hnf(new)
    assert a.cols==b.cols
    ix=[max(i for i in range(b.rows) if b[i,j]) for j in range(b.cols)]
    f=b[ix,:].inv()*a[ix,:]
    assert b*f==a and all(c.q==1 for c in f)
    assert smith(f)==[1]*(a.cols-loss)+[p]*loss


def intersect(a,b):
    A,B=hnf(a),hnf(b)
    return koutput(Matrix.hstack(A,zeros(A.rows,B.cols)),Matrix.hstack(A,-B))


def branchchecks(p,N,m,n,a,degree):
    C=Chart(p,N,m,n,a)
    rank=C.r*degree
    dst=C.Q*degree
    rootD=C.D*degree
    id0=eye(degree)
    J=Sp(kronecker_product(id0,C.branch()))
    post=Sp.diag(J,J,J)
    X0,Y0=C.mult(a*C.M,0),C.mult(0,a*C.L)
    scalar=C.branchpower(a*C.M*C.L)
    x0=Sp(kronecker_product(id0,X0))
    x1=Sp(kronecker_product(id0,scalar))
    if degree==1:
        # Over every prime, the real star's two statuses and their difference.
        statuses=(zeros(1),eye(1))
    else:
        # A rank-two cyclotomic subring of the full rank-eight palette ring;
        # used to check both-nonzero unit differences at every prime, even 2.
        omega=Matrix([[0,-1],[1,1]])
        statuses=(zeros(2),eye(2),omega)
        assert all(abs((v-u).det())==1 for u,v in combinations(statuses,2))
    def row(u,o,branch=False):
        x=x1 if branch else x0
        y=scalar if branch else Y0
        r=dst if branch else rank
        v=Sp(kronecker_product(u,y))
        z=Sp.zeros(r,r)
        return Sp.hstack(v,-x,z) if o==-1 else Sp.hstack(v,z,-x)
    before,after,old,keep={},{},{},{}
    for u,o in product(range(len(statuses)),(-1,1)):
        before[u,o]=row(statuses[u],o)
        after[u,o]=row(statuses[u],o,True)
        old[u,o]=koutput(post,before[u,o])
        keep[u,o]=koutput(Sp.eye(3*dst),after[u,o])
        rel(old[u,o],keep[u,o],p,rootD*bool(u))
    pairs_count=0
    for u,v,o in product(range(len(statuses)),range(len(statuses)),(-1,1)):
        for o2 in (-1,1):
            b0,b1=old[u,o],old[v,o2]
            a0,a1=keep[u,o],keep[v,o2]
            if o==o2:
                cost_sum=rootD*((bool(u)+bool(v)) if u!=v else bool(u))
                cost_inter=rootD*bool(u and u==v)
            else:
                cost_sum=rootD*bool(u and v)
                cost_inter=rootD*bool(u or v)
            rel(Matrix.hstack(b0,b1),Matrix.hstack(a0,a1),p,cost_sum)
            raw=koutput(post,Sp.vstack(before[u,o],before[v,o2]))
            actual=koutput(Sp.eye(3*dst),Sp.vstack(after[u,o],after[v,o2]))
            rel(raw,actual,p,cost_inter)
            assert hnf(raw)==hnf(intersect(b0,b1))
            pairs_count+=1
    return 2*len(statuses),pairs_count


def counts():
    # These are exactly the original star and full-six selectors per moved
    # site, from the original construction checkers. Test every label/carry.
    xcounts=ocounts=full=0
    labels=list(product(range(3),(1,-1),(1,-1)))
    selectors=list(product(range(3),product((1,-1),repeat=3)))
    for i,s,t in labels:
        star_s=sum(64*(mid==i) for mid in range(3))
        star_t=sum(31*(t==sgn[i]) for _,sgn in selectors)
        star_v=1216*(s==1)
        assert (star_s,star_t,star_v)==(64,372,1216*int(s==1))
        for flags in product((0,1),repeat=2):
            assert star_s+star_t==436
            assert star_v in (0,1216)
            xcounts+=1
            ocounts+=1
    for site in range(4):
        for i,s,t in labels:
            ordinary=sum(16*(t==sgn[i]) for _,sgn in selectors)
            rich=sum(28*(2*i+int(t==1)!=0) for mid in range(3))
            for flags in product((0,1),repeat=2):
                assert ordinary==192
                assert rich==(0 if (i,t)==(0,-1) else 84)
                full+=1
    return xcounts,ocounts,full


def palette_units():
    # All actual cyclotomic status differences, over Z itself, not the
    # degree-two subset used to stress-test the mixed matrices above.
    x=Symbol("x")
    phi=Poly(cyclotomic_poly(30,x),x)
    def mul(c):
        return Matrix(8,8,lambda i,j:rem(Poly(c*x**j,x),phi).nth(i))
    palette=(0,1,x,x**2,x**3,x**4)
    units=[abs(mul(v-u).det()) for u,v in combinations(palette,2)]
    assert units==[1]*15
    return len(units)


if __name__=="__main__":
    cases=[(p,1,m,n,a,1) for p,(m,n,a) in product((2,3,5),((2,2,1),(3,3,1),(4,6,1)))]
    cases += [(p,1,2,2,1,2) for p in (2,3,5,7)]
    cases += [(2,1,3,3,0,2),(3,2,2,2,1,1),(2,1,3,3,2,1)]
    data=[branchchecks(*case) for case in cases]
    print("Single-flag exact Smith checks, true mixed sums/intersections:",
          tuple(sum(row[i] for row in data) for i in range(2)))
    print("Star central, star private, all-six actual charged label/carry counts:",counts())
    print("Full cyclotomic integer-unit status differences:",palette_units())
