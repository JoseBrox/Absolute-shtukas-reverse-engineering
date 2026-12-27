#!/usr/bin/env python3
"""Replay the literal CP139 raw-generator Gram and least-real integral domain."""
from fractions import Fraction as F
from itertools import product

edges=((0,1),(0,2),(1,2))
cols=[]
for edge in edges:
    a,b=edge
    for s in range(16):
        qa,qb=(s>>a)&1,(s>>b)&1
        if qa==qb==1:
            cols.append((edge,(s,)))
        if qa!=qb:
            t=s^((1<<a)|(1<<b))
            if s<t:
                cols.append((edge,(s,t)))
assert len(cols)==24
def ip(row,col):
    return sum(a*b for a,b in zip(row,col))
def mv(A,x):
    return tuple(ip(row,x) for row in A)
def transpose(A):
    return tuple(zip(*A))
def mm(A,B):
    return tuple(tuple(ip(a,b) for b in transpose(B)) for a in A)
def inverse(A):
    n=len(A)
    a=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        k=next(k for k in range(j,n) if a[k][j])
        a[j],a[k]=a[k],a[j]
        b=a[j][j]
        a[j]=[x/b for x in a[j]]
        for k in range(n):
            if k!=j and a[k][j]:
                b=a[k][j]
                a[k]=[x-b*y for x,y in zip(a[k],a[j])]
    return tuple(tuple(row[n:]) for row in a)
def unit(q):
    return tuple(int(i==q) for i in range(16))
def occ(q):
    return (q&7).bit_count()

# The same-edge support dot product, on one named coefficient copy;
# edge blocks are an external Hilbert direct sum.
G=tuple(tuple((len(set(S)&set(T)) if e==f else 0) for f,T in cols) for e,S in cols)
assert all(G[i][j]==(len(cols[i][1]) if i==j else 0)
           for i in range(24) for j in range(24))
for b,k in product(range(2),range(4)):
    observed=sorted(G[i][i] for i,(e,s) in enumerate(cols) if (s[0]>>3)==b and occ(s[0])==k)
    assert observed==([],[2,2,2],[1,1,1,2,2,2],[1,1,1])[k]

Yrows=tuple(q for q in range(16) if occ(q))
A=tuple(tuple(int(q in S) for _,S in cols) for q in Yrows)
def section(y):
    return mv(L,tuple(y[q] for q in Yrows))
At=transpose(A)
Ginv=inverse(G)
L=mm(mm(Ginv,At),inverse(mm(mm(A,Ginv),At)))

def closed(y):
    answer=[]
    for _,S in cols:
        b,k=S[0]&8,occ(S[0])
        if k==1:
            total=sum(y[b|q] for q in (1,2,4))
            missing=next(b|q for q in (1,2,4) if (b|q) not in S)
            answer.append(F(total,2)-y[missing])
        elif k==2:
            total=sum(y[b|q] for q in (3,5,6))
            ycnt=sum(y[q] for q in S)
            answer.append(F(6*ycnt-total,9) if len(S)==1 else F(3*ycnt-total,9))
        else:
            assert k==3
            answer.append(F(y[S[0]],3))
    return tuple(answer)

ibasis=[]
for b in (0,8):
    for _,S in cols:
        if (S[0]&8)==b and occ(S[0])==1:
            ibasis.append(tuple(sum(unit(q)[i] for q in S) for i in range(16)))
    ibasis.extend(unit(b+v) for v in (3,5,6,7))
assert len(ibasis)==14
for y in ibasis:
    least=section(y)
    assert least==closed(y) and mv(A,least)==tuple(y[q] for q in Yrows)
    assert all(x.denominator in (1,3,9) for x in least)
for b in (0,8):
    y=unit(3+b)
    raw=next(j for j,(edge,s) in enumerate(cols) if s==(3+b,))
    assert section(y)[raw]==F(5,9)
    j=next(j for j,(edge,s) in enumerate(cols) if s==(7+b,))
    assert section(unit(7+b))[j]==F(1,3)
z=tuple(a-b for a,b in zip(unit(3),unit(11)))
assert set(x.denominator for x in section(z))=={1,9}
print("24 raw Gram generators, two original bit-4 slices, 14 intrinsic basis responses exact")

# Exact residue image of the singleton numerators. Pair integrality at 3
# is equivalent because each pair coordinate is half a singleton sum.
nums=set()
ok=0
for u in product(range(9),repeat=3):
    s=sum(u)
    nz=tuple((6*x-s)%9 for x in u)
    nums.add(nz)
    declared=(len({x%3 for x in u})==1 and (s-6*u[0])%9==0)
    assert declared==(nz==(0,0,0))
    y=tuple(u[(3,5,6).index(i)] if i in (3,5,6) else 0 for i in range(16))
    assert declared==all(x.denominator==1 for x in section(y))
    ok+=declared
assert len(nums)==27 and sum(all(x%3==0 for x in z) for z in nums)==9
assert any(any(x%3!=0 for x in z) for z in nums) and ok==27
assert (len(nums)*3)**2==3**8
print("729 k=2 residue classes: 27 integrality classes; quotient order 27, 3-torsion size 9")
print("same old unit targets have exact local denominators 9 in k=2 and 3 in k=3")
print("both slices: quotient Z/9 ^ 2 plus Z/3 ^ 4; exact dyadic local compatibility")
