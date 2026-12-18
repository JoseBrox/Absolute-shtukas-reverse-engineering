#!/usr/bin/env python3
"""Exact controls for the corrected signed-foldd external graph atlas."""
from itertools import combinations, product
from sympy import Matrix, ZZ, eye, kronecker_product, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

V=16
I4=eye(4)
T=I4.copy(); T[1,1]=-1; T[1,2]=1
U=I4.copy(); U[2,2]=-1; U[2,1]=1
s3=[I4,T,U,T*U,U*T,T*U*T]
assert len({tuple(F) for F in s3})==6 and (T*U)**3==I4

def rs(A):
    return tuple(abs(int(a)) for a in smith_normal_form(A,domain=ZZ).diagonal() if a)
def image(A):
    return hermite_normal_form(A.T).T
def orb(A,G):
    for _ in range(24):
        B=image(Matrix.vstack(A,*(A*g for g in G)))
        if B==A:
            return B
        A=B
    raise AssertionError("lattice did not stabilize")
def read(*colors):
    return Matrix([[int(t==w or t==w^e) for t in range(V)]
                   for e in colors for w in range(V) if w<w^e])
def rk2(A):
    basis={}
    for row in A.tolist():
        m=sum((int(x)&1)<<i for i,x in enumerate(row))
        while m:
            t=m.bit_length()
            if t not in basis:
                basis[t]=m; break
            m ^= basis[t]
    return len(basis)

# Local supported-color closures. Arbitrary permutations of actual disjoint
# two-unit targets and two equal coefficients test true mid-to-corner moves.
m=8
Id=eye(m)
R=Matrix.vstack(Matrix.hstack(Id,zeros(m),zeros(m),Id),
                Matrix.hstack(zeros(m),Id,Id,zeros(m)))
T0=kronecker_product(T,Id); T1=kronecker_product(U,Id)
local_cases=0
for js,ks in [([],[]),([0],[]),([],[1]),([0],[0]),([0],[1]),
              ([0,1],[0,2]),([0,2],[0,2])]:
    L0,L1=zeros(m),zeros(m)
    for i,(L,idx) in enumerate([(L0,j) for j in js]+[(L1,k) for k in ks]):
        L[2*i,idx]=L[2*i+1,idx]=(-1)**i
    S=eye(4*m); S[:m,m:2*m]=L0; S[:m,2*m:3*m]=L1
    F0,F1=(S*E*S.inv() for E in (T0,T1))
    assert F0**2==F1**2==(F0*F1)**3==eye(4*m)
    assert rs(orb(R,[F0]))==(1,)*(2*m)+(3,)*m
    assert rs(orb(R,[F0.T]))==(1,)*(3*m)
    assert rs(orb(R,[F0,F0.T]))==(1,)*(3*m)+(3,)*len(js)
    n3=len(set(js)&set(ks))
    assert rs(orb(R,[F0,F1,F0.T,F1.T]))==(1,)*(3*m+len(js)+len(ks)-n3)+(3,)*n3
    local_cases+=4

# Full six graph, nontrivially shifted row indices within spectator
# corners, and all genuine coordinate-fixed sheets in the signed group.
N=2
G=kronecker_product(read(*(i^j for i,j in combinations((8,4,2,1),2))),eye(N))
assert rs(G)==(1,)*28+(2,)*4
S=eye(V*N)
# sectors: old increasing binary word order, local middles 1,2 and c=3
for wt in (0,3):
    for mid in (1,2):
        S[((3<<2)|wt)*N+1,((mid<<2)|wt)*N]+=(-1)**mid
        S[((wt<<2)|3)*N,((wt<<2)|mid)*N+1]+=(-1)**mid
Si=S.inv()
AF=S*kronecker_product(T,I4,eye(N))*Si
for M in (AF,AF.T):
    assert rs(Matrix.vstack(G,G*M))==(1,)*(V*N)
sheet_cases=0
for A,B in product(s3,repeat=2):
    H=S*kronecker_product(A,B,eye(N))*Si
    for M in (H,H.inv().T):
        for j,s in product((8,4,2,1),range(2)):
            ix=[w*N+d for w in range(V) if bool(w&j)==bool(s) for d in range(N)]
            assert rk2(G*M[:,ix])==len(ix)
            sheet_cases+=1

# Neutral changed-last graph exact Smith tests.
i,j,k,l=8,4,2,1
g,h,q=i^j,i^k,j^k
B=zeros(V,4)
for t in range(4):
    for w,s in [(t,1),(t^g,-1),(t^h,-1),(t^g^h,1)]:
        B[w,t]=s
assert read(g,h)*B==zeros(16,4)
H=Matrix.hstack(*(eye(V).col(w)+eye(V).col(w^h) for w in range(V) if w<w^h))
C=read(q)
patterns={(False,False):((2,)*4,(2,)*4),(True,False):((1,)*4,(1,)*4),
          (False,True):((1,1),(1,1)),(True,True):((1,1,3,3),(1,)*4)}
for a,b in product((I4,T,U),repeat=2):
    M=kronecker_product(a,b)
    K=(a!=I4,b!=I4)
    for x,F in enumerate((M,M.T)):
        assert rs(C*F*B)==patterns[K][x]
        assert rk2(C*F*H)>0

# Original CP-276 n=60000; ordinary selectors and second element of each
# rich palette pair, with synchronized member positions in 01 and 23.
for e in (0,2):
    nbr=[[x for x in range(4) if x!=i] for i in (e,e+1)]
    a,b=nbr[0].index(e+1),nbr[1].index(e)
    assert a==b
    selectors=list(product((-1,1),repeat=3))
    assert sum(t[a]==1 for t in selectors)*2==len(selectors)
    assert 2*a+1 in (1,3,5)
m0=60000//4; active=60000*(192+2*42)//20000
assert (m0,active,active//3,2*active//3)==(15000,828,276,552)
assert (m0+active,m0+2*active,2*60000//16)==(15828,16656,7500)
assert 276*2500==23*30000
print(local_cases,"exact local orbit Smith controls;",sheet_cases,"actual signed sheet checks;",
      "18 triangle tests; all source counts exact")

# Complementary active-gauge difference ranks in the actual disclosed
# target order. Per minority: 8 ordinary selectors then a rich block.
def act_mover(pos,d):
    seq=[a[pos]==1 for a in product((-1,1),repeat=3)
             for one in range(16*d)]+[True]*(28*d)
    return {i for i,a in enumerate(seq*3) if a}
P0,M0=act_mover(0,1),act_mover(0,2)
P2,M2=act_mover(2,1),act_mover(2,2)
assert (len(P0),len(M0),len(P2),len(M2))==(276,552,276,552)
assert (len(P0^M0),len(P0|M0),len(P2|M2),len(M2)+
        sum(i not in M2 and i+468 not in M2 for i in P2))==(532,680,688,552)
print("four actual complementary-gauge difference ranks (532, 680, 688, 552)")
