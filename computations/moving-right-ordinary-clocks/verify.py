#!/usr/bin/env python3
"""Exact finite checks of ordinary clocks across a moving right aperture."""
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


H={p:[F(0)]*4 for p in PRIMES}
for (rw,n0,n1),(lw,P0,P1) in product(atoms,left):
    B,C=mat(n0,P0),mat(n1,P1)
    # The dual of the sum of the dual lattices is their ordinary meet.
    inv=[as_int(42*X.inv().T) for X in (B,C)]
    K=as_int(42*hnf(Matrix.hstack(*inv)).inv().T)
    assert simultaneous_hnfs(B,C)==hnf(K)
    for p in H:
        x,y,z=rankp(B,p),rankp(C,p),rankp(Matrix.hstack(B,C),p)
        u=x+y-z
        assert rankp(K,p)==u
        assert abs(K.det())%p**(3-u)==0 and abs(K.det())%p**(4-u)!=0
        for i,w in enumerate((u,x-u,y-u,3-z)):
            H[p][i]+=rw*lw*w/6
for p,m,e in [(2,F(7,36),F(401,3456000)),(3,F(1,18),F(1,14400)),(7,F(5,36),F(161,3456000))]:
    assert H[p]==[1-m-e,e,e,m-e]
    print(p,H[p], 'each sign',e)
print('40 literal signed block pairs: det=+1 CRT charts, both original HNFs, and the scaled-dual intersection HNF')

# Full independent right graph fixture on literal named right domains.
n=16; I=eye(n); u1,u2a,u2b,u3=9,11,12,14
rr={j:I[:,j]+I[:,n-1-j] for j in range(u1,n)}
B=I.copy()
for j in range(u1,u3):
    B[:,j]=rr[j]
Bi=B.inv()
def P(j): return [I[:,k] for k in range(j)]
def RR(j): return [rr[k] for k in range(j,n)]
def QQ(j): return [I[:,k] for k in range(j,n)]
def adjust(col):
    x=[col[j*n:(j+1)*n,0] for j in range(3)]
    for j in (0,1):
        for k in range(u3,n):
            x[j]=x[j]-x[j][k]*I[:,n-1-k]
    x=[Bi*y for y in x]
    return Matrix([x[j][k] for k in range(n) for j in range(3)])

for up in (u2a,u2b):
    terms={'1+':P(u1),'1-':RR(u1),'2+':P(up),'2-':RR(up),'3+':P(u3),'3-':QQ(u3)}
    for paid in (set(),{'1'},{'2','3'},A):
        full=Matrix.hstack(*(adjust(Matrix.vstack(*(a*x*(Q[r] if r[0] in paid else 1) for a in R[r]))) for r in terms for x in terms[r]))
        expected=diag(*(hnf(mat(tt[0 if j<u1 else 1 if j<up else 2 if j<u3 else 3],paid)) for j in range(n)))
        assert hnf(as_int(full))==expected
print('8 complete 48-row original right graph HNFs; common bottom shear exact')
