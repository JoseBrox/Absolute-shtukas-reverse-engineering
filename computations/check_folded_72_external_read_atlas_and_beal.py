#!/usr/bin/env python3
"""Exact CP283 pure-group actions, external read completion, and mixed graph census."""
from collections import Counter
from itertools import combinations, permutations, product
from sympy import Matrix, ZZ, eye, kronecker_product, zeros
from sympy.matrices.normalforms import smith_normal_form

n=16
i,j,k,l=8,4,2,1
bits=(i,j,k,l)


def read(*colors):
    return Matrix([[int(t in (w,w^e)) for t in range(n)]
                   for e in colors for w in range(n) if w<w^e])


def smith(A):
    D=smith_normal_form(A,domain=ZZ)
    return tuple(abs(int(D[t,t])) for t in range(min(D.shape)) if D[t,t])


def key(A):
    return tuple(int(t) for t in A)


R_all=read(*(a^b for a,b in combinations(bits,2)))
assert smith(R_all)==(1,)*14+(2,2)
Pcols=Matrix([[int(w.bit_count()%2==p) for p in (0,1)] for w in range(n)])
B0=eye(4)
vs=[B0.col(1),B0.col(2),-B0.col(1)-B0.col(2)]
L=[Matrix.hstack(B0.col(0),vs[pi[0]],vs[pi[1]],B0.col(3))
   for pi in permutations(range(3))]
swap=zeros(n)
for w in range(n):
    swap[((w&3)<<2)|(w>>2),w]=1
G=[(swap if s else eye(n))*kronecker_product(a,b)
   for a,b,s in product(L,L,range(2))]
Gset={key(Z) for Z in G}
assert len(Gset)==72
assert all(abs(Z.det())==1 for Z in G)
assert all(key(X*Y) in Gset for X,Y in product(G,repeat=2))

# Explicit group involution on the first old middle plane.
J=eye(4)
J[2,2]=-1
J[1,2]=-1
S_A=kronecker_product(J,eye(4))
assert key(S_A) in Gset and S_A*S_A==eye(n)
assert smith(Matrix.vstack(R_all,R_all*S_A))==(1,)*n
ports=eye(n)[:,[0,i]].T
assert smith(Matrix.vstack(R_all,ports))==(1,)*n
# A separate invariant read module: old weight 0 and four weight-one reads.
independent=(0,i,j,k,l)
Sep=eye(n)[:,independent].T
assert smith(Matrix.vstack(R_all,Sep))==(1,)*n
assert all(smith(Matrix.vstack(Sep,Sep*Z))==(1,)*5 for Z in G)

# Whole old/folded proper coordinate faces: a mod-2 old kernel vector
# pulled back to any listed frame has both values of every physical label.
F=eye(4); F[1,2]=1
F_other=eye(4); F_other[2,1]=1
actual_frames=[kronecker_product(a,b) for a,b in product([eye(4),F,F_other],repeat=2)]
sheet_controls=0
for Z in G:
    for H in actual_frames:
        old_kernel=(Z*H).inv()*Pcols
        for e,o in [(1,0),(0,1),(1,1)]:
            s=[w for w in range(n) if (e*old_kernel[w,0]+o*old_kernel[w,1])%2]
            assert all({bool(w & b) for w in s}=={False,True} for b in bits)
            sheet_controls+=1

# Exact antisymmetry basis for full lower g and scalar middle h.
g,h,q=i^j,i^k,j^k
R_last=read(q)
B=zeros(n,4)
for t in range(4):
    for w,s in [(t,1),(t^g,-1),(t^h,-1),(t^g^h,1)]:
        B[w,t]=s
assert read(g)*B==zeros(8,4) and read(h)*B==zeros(8,4)
assert smith(R_last*B)==(2,2,2,2)
assert smith(R_last*S_A*B)==(3,3,3,3)
assert smith(R_last*S_A.T*B)==(1,1,1,1)
H=Matrix.hstack(*(eye(n).col(w)+eye(n).col(w^h) for w in range(n) if w<w^h))
counts=[]
for dual in (False,True):
    C=Counter()
    for Z in G:
        Q=R_last*(Z.T if dual else Z)
        d=smith(Q*B)
        local=-1 if any(int(t)%2 for t in Q*H) else 0
        C[d,local]+=1
    counts.append(C)
assert counts[0]=={((),0):2,((1,1),-1):12,((1,)*4,-1):16,
                  ((1,1,3,3),-1):36,((2,)*4,-1):2,((3,)*4,-1):4}
assert counts[1]=={((),0):2,((1,1),-1):12,((1,)*4,-1):52,
                  ((1,1,3,3),-1):4,((2,)*4,-1):2}
print("5,184 exact group products;",sheet_controls,"old/folded field-kernel controls;",
      "2-port and 5-port certificates; 144 exact changed-mark Smith/local tests")
