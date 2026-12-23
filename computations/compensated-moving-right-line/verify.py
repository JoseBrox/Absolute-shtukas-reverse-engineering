#!/usr/bin/env python3
"""Exact multireading ordinary CRT and trajectory checks on a compensated right line."""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod
from sympy import Matrix, eye, diag
from sympy.matrices.normalforms import hermite_normal_form as hnf

Q={'1+':2,'1-':7,'2+':7,'2-':2,'3+':2,'3-':7}
R={'1+':(1,2,0),'1-':(1,0,0),'2+':(1,1,1),'2-':(0,1,0),'3+':(1,0,3),'3-':(0,0,1)}
d=F(1,4800); ell=4*d; v=F(2,3); g=F(1,120)
tt=('1+','2+','3+'),('1-','2+','3+'),('1-','2-','3+'),('1-','2-','3-')
atoms=[(v,tt[0],tt[0]),(F(1,12),tt[1],tt[1]),(d,tt[2],tt[1]),
       (F(1,12)-d,tt[2],tt[2]),(F(1,6),tt[3],tt[3])]
A={'1','2','3'}
left=[(v-ell-2*g,A,A),(ell,A,{'2','3'}),(ell,set(),{'3'}),
      (g,{'1','2'},{'1','2'}),(g,{'3'},{'3'}),(g,{'1'},{'1'}),(g,{'2','3'},{'2','3'}),
      (2-(v+ell+2*g),set(),set())]
assert sum(w for w,*_ in atoms)==1 and sum(w for w,*_ in left)==2

def mat(ns, paid):
    return Matrix.hstack(*(Matrix(R[r])*(Q[r] if r[0] in paid else 1) for r in ns))

def rankp(A,p):
    a=[[int(x)%p for x in A.row(i)] for i in range(A.rows)];h=0
    for j in range(A.cols):
        i=next((k for k in range(h,A.rows) if a[k][j]),None)
        if i is None:
            continue
        a[i],a[h]=a[h],a[i]
        inv=pow(a[h][j],-1,p)
        a[h]=[x*inv%p for x in a[h]]
        for i in range(h+1,A.rows):
            t=a[i][j];a[i]=[(x-t*y)%p for x,y in zip(a[i],a[h])]
        h+=1
    return h

def as_int(A):
    assert all(x.q==1 for x in A)
    return A.applyfunc(int)

PRIMES = (2, 3, 7)
ZERO = (0, 0, 0)


def enlarge(space, vector, p):
    return {tuple((x + a*y) % p for x, y in zip(v, vector))
            for v in space for a in range(p)}


def column_space(A, p):
    result = {ZERO}
    for j in range(A.cols):
        result = enlarge(result, tuple(int(x)%p for x in A[:,j]), p)
    return result


def joint_frame(B, C, p):
    U, V = column_space(B,p), column_space(C,p)
    whole = ((1,0,0),(0,1,0),(0,0,1))
    frame, span = [], {ZERO}
    for vectors in (sorted(U & V), sorted(U), sorted(V), whole):
        for x in vectors:
            if x not in span:
                frame.append(x)
                span = enlarge(span,x,p)
    assert len(frame)==3
    Fp = Matrix.hstack(*(Matrix(x) for x in frame))
    factor = pow(int(Fp.det())%p, -1, p)
    frame[0] = tuple(x*factor%p for x in frame[0])
    Fp = Matrix.hstack(*(Matrix(x) for x in frame))
    assert Fp.det()%p==1
    return Fp, [[x in W for x in frame] for W in (U,V)]


def elementary_factors(Fp,p):
    A = [[int(x)%p for x in Fp.row(i)] for i in range(3)]
    logged = []
    def add(i,j,x):
        if x%p:
            A[i] = [(a+x*b)%p for a,b in zip(A[i],A[j])]
            logged.append((i,j,x%p))
    for j in range(3):
        if A[j][j]==0:
            k=next(k for k in range(j+1,3) if A[k][j])
            add(j,k,1)
        for i in range(3):
            if i!=j and A[i][j]:
                add(i,j,-A[i][j]*pow(A[j][j],-1,p))
    assert all(A[i][j]==0 for i in range(3) for j in range(3) if i!=j)
    factors = [(i,j,-x) for i,j,x in logged]
    for i in (0,1):
        a=A[i][i]
        # diag(a,a^(-1)) on the (i,2) plane, each factor determinant +1.
        factors.extend([(i,2,a-1),(2,i,1),(i,2,pow(a,-1,p)-1),(2,i,-a)])
    return factors


def simultaneous_hnfs(B,C):
    basis = eye(3)
    d = [[1]*3 for _ in range(2)]
    local_frames = []
    for p in PRIMES:
        Fp, retained = joint_frame(B,C,p)
        local_frames.append(Fp)
        for s in range(2):
            for j in range(3):
                if not retained[s][j]:
                    d[s][j] *= p
        rest=prod(q for q in PRIMES if q!=p)
        for i,j,x in elementary_factors(Fp,p):
            basis[:,j] += (x*rest*pow(rest,-1,p)%42)*basis[:,i]
    assert basis.det()==1
    for p,Fp in zip(PRIMES,local_frames):
        assert all((u-v)%p==0 for u,v in zip(basis,Fp))
    assert [hnf(basis*diag(*row)) for row in d]==[hnf(B),hnf(C)]
    return hnf(basis*diag(*(lcm(d[0][j],d[1][j]) for j in range(3))))




def compensated_grid(nodes):
    increments=[b-a for a,b in zip(nodes,nodes[1:])]
    m=len(increments)
    right=[
        ('fixed',v,[tt[0]]*(m+1)),
        ('fixed',F(1,12),[tt[1]]*(m+1)),
        ('fixed',F(1,12)-d,[tt[2]]*(m+1)),
        ('fixed',F(1,6),[tt[3]]*(m+1)),
    ] + [('swept',w,[tt[2] if j<i else tt[1] for j in range(m+1)])
         for i,w in enumerate(increments,1)]
    lows=[
        ('fixed',v-ell-2*g,[A]*(m+1)),
        ('fixed',g,[{'1','2'}]*(m+1)),
        ('fixed',g,[{'3'}]*(m+1)),
        ('fixed',g,[{'1'}]*(m+1)),
        ('fixed',g,[{'2','3'}]*(m+1)),
        ('fixed',2-(v+ell+2*g),[set()]*(m+1)),
    ] + [('lost',4*w,[A if j<i else {'2','3'} for j in range(m+1)])
         for i,w in enumerate(increments,1)
    ] + [('gained',4*w,[set() if j<i else {'3'} for j in range(m+1)])
         for i,w in enumerate(increments,1)]
    count=0
    clocks={p:[[F(0)]*(m+1),F(0),F(0),F(0),F(0)] for p in PRIMES}
    for (rt,rw,right_list),(lt,lw,left_list) in product(right,lows):
        B=[mat(ns,paid) for ns,paid in zip(right_list,left_list)]
        lattice_basis=eye(3)
        diagonals=[[1]*3 for _ in B]
        for p in PRIMES:
            spaces=[column_space(A0,p) for A0 in B]
            if rt=='swept' and lt=='lost' and p==7:
                C=Matrix.hstack(*(Matrix(R[x]) for x in ('3+','2-','1-')))
            elif rt=='swept' and lt=='gained' and p==2:
                C=Matrix.hstack(*(Matrix(R[x]) for x in ('1-','2-','2+')))
            else:
                different=next((k for k in range(len(B)) if spaces[k]!=spaces[0]),0)
                assert all(W in (spaces[0],spaces[different]) for W in spaces)
                C,_=joint_frame(B[0],B[different],p)
            C[:,0]=C[:,0]*pow(int(C.det())%p,-1,p)
            C=C.applyfunc(lambda x:int(x)%p)
            assert C.det()%p==1
            rest=42//p
            for i,j,x in elementary_factors(C,p):
                lattice_basis[:,j] += (x*rest*pow(rest,-1,p)%42)*lattice_basis[:,i]
            columns=[tuple(int(x) for x in C[:,i]) for i in range(3)]
            paths=[[int(z not in W) for W in spaces] for z in columns]
            for k,W in enumerate(spaces):
                unit={ZERO}
                for i,z in enumerate(columns):
                    if paths[i][k]==0:
                        unit=enlarge(unit,z,p)
                    else:
                        diagonals[k][i]*=p
                assert unit==W
            rowmass=rw*lw/6
            for trajectory in paths:
                for k,exponent in enumerate(trajectory):
                    clocks[p][0][k]+=rowmass*exponent
                events=sum(a!=b for a,b in zip(trajectory,trajectory[1:]))
                assert events<=2 if p==2 else events<=1
                clocks[p][1]+=rowmass*(events>=1)
                clocks[p][2]+=rowmass*(events>=2)
                clocks[p][3]+=rowmass*(trajectory[-1]-trajectory[0]==1)
                clocks[p][4]+=rowmass*(trajectory[-1]-trajectory[0]==-1)
        assert lattice_basis.det()==1
        for A0,dg in zip(B,diagonals):
            assert hnf(A0)==hnf(lattice_basis*diag(*dg))
        strict_meet=as_int(42*hnf(Matrix.hstack(*(as_int(42*A0.inv().T) for A0 in B))).inv().T)
        expected=hnf(lattice_basis*diag(*(lcm(*(ds[j] for ds in diagonals)) for j in range(3))))
        assert hnf(strict_meet)==expected
        count+=1
    for p,mean,eps in ((2,F(7,36),F(401,3456000)),(3,F(1,18),F(1,14400)),(7,F(5,36),F(161,3456000))):
        assert clocks[p][0]==[mean]*(m+1)
        pulse = (d*d-sum(s*s for s in increments))/3 if p==2 else 0
        assert clocks[p][1:] == [2*eps+pulse,pulse,eps,eps]
    print(count, "multi-reading CRT cells; maximum event counts, means and endpoint signs checked; p2 pulse rank",clocks[2][2])
for g0 in ((0,1),(0,F(1,2),1),(0,F(1,7),F(2,7),F(5,7),F(9,10),1)):
    compensated_grid(tuple(x*d for x in g0))
