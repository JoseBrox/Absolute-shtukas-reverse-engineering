#!/usr/bin/env python3
"""Exact old graph/actual CP276 fold calculations over the 16-word lattice."""
from itertools import combinations,product
from sympy import Matrix, eye, zeros, ZZ
from sympy.matrices.normalforms import smith_normal_form

V=16
# ++,+-,-+,-- in each two-bit block corresponds to 00,01,10,11.
i,j,k,l=8,4,2,1
bits=(i,j,k,l)
C=[x^y for x,y in combinations(bits,2)]
N1=zeros(V)
N2=zeros(V)
for w in range(V):
    if w&(i|j)==i: N1[w^i^j,w]=1
    if w&(k|l)==k: N2[w^k^l,w]=1
T1=eye(V)+N1
T2=eye(V)+N2
T=T1*T2
assert N1*N1==N2*N2==zeros(V) and T1*T2==T2*T1
assert T1.det()==T2.det()==T.det()==1

def read(*colors):
    rows=[]
    for g in colors:
        for u in range(V):
            if u<u^g:
                rows.append([int(w in (u,u^g)) for w in range(V)])
    return Matrix(rows)

def idx(test):
    return [w for w in range(V) if test(w)]

def pins(ix):
    return eye(V)[:,ix]

def diag(M):
    S=smith_normal_form(M, domain=ZZ)
    return [abs(S[t,t]) for t in range(min(S.shape)) if S[t,t]]

def rank2(M):
    rows=[[int(x)%2 for x in M.row(i)] for i in range(M.rows)]
    n=M.cols
    p=0
    for j in range(n):
        k=next((k for k in range(p,len(rows)) if rows[k][j]),None)
        if k is None: continue
        rows[p],rows[k]=rows[k],rows[p]
        for k in range(p+1,len(rows)):
            if rows[k][j]: rows[k]=[x^y for x,y in zip(rows[k],rows[p])]
        p+=1
    return p

R=read(*C)
assert diag(R)==[1]*14+[2]*2
Cmat=Matrix([[int(w.bit_count()%2==p) for p in (0,1)] for w in range(V)])
assert rank2(R*Cmat)==0
for Z in (T1,T2,T,T1.T,T.T):
    assert rank2(R*Z*Cmat)==2
    assert diag(Matrix.vstack(R,R*Z))==[1]*16
for p in (0,1):
    ix=idx(lambda w: bool(w&j)==p)
    P0=pins(ix)
    Pi=T1*P0*P0.T*T1.inv()
    assert rank2(R*Pi*Cmat)==2
    assert diag(R*T1*P0)==[1]*8
both=[]
for a,b in product((0,1),repeat=2):
    ix=idx(lambda w:bool(w&j)==a and bool(w&l)==b)
    P0=pins(ix)
    Pi=T*P0*P0.T*T.inv()
    both.append(rank2(R*Pi*Cmat))
    assert diag(R*T*P0)==[1]*4
assert both==[2,2,2,1]

Pp=pins(idx(lambda w:not w&j))
Pm=pins(idx(lambda w:w&j))
Ep=Pp*Pp.T; Em=Pm*Pm.T
assert T1*Ep*T1.inv()==Ep+N1
shapes=[
    ((k^l,),8,[1]*4,[1]*4),
    ((i^k,),12,[1]*8,[1]*4),
    ((j^k,),16,[1]*8,[1]*8),
    ((i^j,),16,[1]*4+[2]*4,[1]*8),
    ((k^l,i^k),14,[1]*8,[1]*6),
    (tuple(C),16,[1]*8,[1]*8),
]
for colors,n,sp,sm in shapes:
    M=read(*colors)
    # Row actions: N^vee takes a source of row coefficients on b to a.
    cl=Matrix.vstack(M*Ep,M*Em,M*Em*N1)
    assert diag(cl)==[1]*n
    assert diag(Matrix.vstack(cl,cl*T1,cl*(Ep+N1)))==[1]*n
    assert diag(M*T1*Pp)==sp and diag(M*T1*Pm)==sm

# Exact joint two-port certificate: one old a-read in each old plus cycle.
M=read(k^l,i^k)
ports=pins([i,i^k]).T
assert diag(Matrix.vstack(M,ports))==[1]*14
# Both single- and two-fold external transport remain unit as soon as
# one parity coordinate per old component is recorded.
ports=pins([0,i]).T
aug=Matrix.vstack(R,ports)
for Z in (T1,T2,T,T1.T,T.T):
    assert diag(Matrix.vstack(aug,aug*Z))==[1]*V
# Same old disjoint+cross observation, with the other actual anchor.
Nother=N1.T
Eother=pins(idx(lambda w:not w&i))
Eother=Eother*Eother.T
Nother_rows=M*(eye(V)-Eother)*Nother
assert diag(Matrix.vstack(M*Eother,M*(eye(V)-Eother),Nother_rows))==[1]*V

print("five exact full-fold transport tests; six sharp folded-sheet projections; "
      "six primitive read-closure tables; joint two-port certificate and sharp opposite-anchor cost")
