#!/usr/bin/env python3
"""Reveal-six actual grades, q-port source hulls, and full/embedded bipolar joints."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy

from sympy import Matrix, ZZ, diag, eye, kronecker_product as kp, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form

# Exact reveal-six grade order; no floating-point comparison is used.
assert 2**232 < 5**100 < 2**233
a,b=Q(27,8)-Q(5,8)*Q(233,100), Q(27,8)-Q(5,8)*Q(232,100)
c,d=Q(72,100),Q(74,100)
assert c*c < Q(8,15)*(a-a*a/4) and Q(8,15)*(b-b*b/4) < d*d
assert -2*c < -b/2 < 0 < 3*c-b and 3*d-a < a/2+c and b/2+d < a+c
# Integer ranks label the grades, without confusing them with the size-ten cell.
gtable=((4,1,2),(1,0,5),(2,5,6))  # use 0,1,2,4,5,6, preserving their order
W=list(product(range(2),repeat=4))   # 0 minus, 1 plus
ranks=[gtable[w[0]+w[1]][w[2]+w[3]] for w in W]
assert sum(t==0 for t in ranks)==4
for k in range(4):
    for j,w in enumerate(W):
        other=[w[t] for t in range(4) if t not in (k,k^1)]
        if w[k]==0 and w[k^1]==1 and other[0]==other[1]:
            t=list(w);t[k]=1
            assert ranks[W.index(tuple(t))]>ranks[j]  # actual upward CP276 arcs

def snf(A):
    B=smith_normal_form(A,domain=ZZ)
    return [abs(int(B[i,i])) for i in range(min(B.shape)) if B[i,i]]

def vp(k,p):
    r=0
    while k%p==0:r+=1;k//=p
    return r

def length(A,p,h):
    return sum(max(0,h-vp(e,p)) for e in snf(A))

n=7;m=6
def u(j):
    A=zeros(n)
    for k in range(n): A[(k+j)%n,k]=m**((k+j)//n)
    return A

K=4
b0,b1,b2,b3=[eye(4)[:,i] for i in range(4)]
z=b1-b2
ua,ub=b0+b1,b2+b3
mat=lambda v,j:kp(v,u(j))
old=Matrix.hstack(mat(z,K),mat(ub,K+3),mat(b3-b0,K+1))
H0=Matrix.hstack(mat(z,K),mat(ua,K),mat(ub,K))
HL=Matrix.hstack(mat(z,K),mat(ua,K),mat(ub,K+1))
HR=Matrix.hstack(mat(z,K),mat(ub,K),mat(ua,K+1))
left_0=Matrix([[0,1],[0,1]])
left_1=Matrix([[1,0],[1,0]])
bport=lambda B:kp(kp(eye(2),B),eye(n))
old_hulls=[]
for P,Qh in ((left_0,HL),(left_1,HR)):
    for B in (P,eye(2)-P):
        assert hnf(Matrix.hstack(old,bport(B)*old))==hnf(Qh)
    S=Qh.gauss_jordan_solve(old)[0]
    assert all(t.q==1 for t in S)
    assert snf(S)==[1]*18+[6]*3
    old_hulls.append(Qh)
assert hnf(Matrix.hstack(*old_hulls))==hnf(H0)
assert snf(H0.gauss_jordan_solve(old)[0])==[1]*17+[6]*4
W0=diag(u(5),u(4),u(4),u(5))
P0=diag(1,0)
assert hnf(Matrix.hstack(old,bport(P0)*old))==hnf(W0)
assert hnf(Matrix.hstack(old,bport(eye(2)-P0)*old))==hnf(W0)
assert hnf(Matrix.hstack(W0,bport(left_0)*W0,bport(left_1)*W0))==hnf(kp(eye(4),u(4)))

# Re-read the exact original weighted path in its quotiented q-sector.
Y=kp(Matrix([[1,0,0,0],[0,0,1,0]]),eye(n)) # first B port of each A, e00,e10
X=kp(Matrix([[0,1,0,0],[0,0,0,1]]),eye(n)) # second B port, e01,e11
j0=Matrix.vstack(Matrix.hstack(u(5),zeros(n)),Matrix.hstack(-u(5),u(7)))
# Section system (alpha,beta,gamma) with alpha=-U gamma, others free.
basis_par=Matrix.vstack(Matrix.hstack(zeros(n),-u(1)),Matrix.hstack(eye(n),zeros(n)),Matrix.hstack(zeros(n),eye(n)))
assert (X-Y)*old*basis_par==zeros(2*n,2*n)
assert hnf(X*old*basis_par)==hnf(j0)
assert hnf(X*old)==hnf(diag(u(4),u(5))) and hnf(Y*old)==hnf(diag(u(5),u(4)))
assert hnf(X*HL)==hnf(diag(u(4),u(5)))
assert hnf(Y*HR)==hnf(diag(u(5),u(4)))
# Same A port section versus projection read U^7 versus U^5, both erasing switch directions.
only_a0=eye(2*n)[:n,:]
assert hnf(only_a0*j0)==hnf(u(5))
valvec=Matrix.vstack(u(2),eye(n))
assert (eye(2*n)[n:,:]*j0*valvec)==zeros(n)
assert hnf(only_a0*j0*valvec)==hnf(u(7))

# Phasewise images and the actual joint embedded/full maps use the EXACT published F.
ctx=runpy.run_path(Path(__file__).with_name("check_paired_bipolar_rank_five_detector.py"))
F=ctx["F"]
off0=ctx["lam_full"]; off1=ctx["dual_full"]
on0=off0*F; on1=off1*F.inv().T
old_sources=(Matrix.hstack(ctx["c1"],ctx["c0"]),ctx["Dual_B"].T)
dualj=Matrix.vstack(Matrix.hstack(u(0),u(2)),Matrix.hstack(u(0),zeros(n)))
def module(J,m):
    r=J.cols
    out=zeros(2*m*n,m*r)
    for j in range(m):
        out[j*n:(j+1)*n,j*r:(j+1)*r]=J[:n,:]
        out[(m+j)*n:(m+j+1)*n,j*r:(j+1)*r]=J[n:,:]
    return out

cases=0
for J,off,on,A,expected in [(j0,off0,on0,old_sources[0],u(5)),(dualj,off1,on1,old_sources[1],u(0))]:
    src=module(J,5); src_old=module(J,2)
    joint=Matrix.vstack(off,on)
    large=kp(joint,eye(n))*src
    embedded=kp(joint*kp(eye(2),A),eye(n))*src_old
    assert large.rank()-embedded.rank()==n
    active=kp(on,eye(n))*src
    idle=kp(off,eye(n))*src
    ds_act,ds_idle,ds_large,ds_embedded,ds_expected = map(snf,(active,idle,large,embedded,expected))
    for p,h in product((2,3),range(1,5)):
        size=lambda d:sum(max(0,h-vp(e,p)) for e in d)
        assert size(ds_act)-size(ds_idle)==2
        assert Q(size(ds_act)-size(ds_idle),20*n)==Q(1,70)
        assert Q(size(ds_act)-size(ds_idle),8*n)==Q(1,28)
        assert size(ds_large)-size(ds_embedded)==size(ds_expected)
        cases+=1
print(f"strict reveal grade order, six stationary hulls, and {cases} actual bipolar marginal/joint depth comparisons passed")
