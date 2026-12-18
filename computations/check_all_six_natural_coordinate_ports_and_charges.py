#!/usr/bin/env python3
"""Exact finite controls: supported faces, S4 ports, dual lanes and 2-charge."""
from itertools import combinations, permutations, product
from fractions import Fraction


bits=(1,2,4,8)
words=tuple(range(16))
def parity(w): return w.bit_count()%2


def covers(V,E):
    for k in range(len(V)+1):
        cs=[set(c) for c in combinations(V,k) if all(set(c)&e for e in E)]
        if cs: return cs


cube_checks=0
for i,P in product(bits,(0,1)):
    V=[w for w in words if parity(w)==P]
    E=[{w,w^i^j} for j in bits if j!=i for w in V if not(w&i)]
    cs=covers(V,E)
    assert len(cs)==2 and all(len(c)==4 for c in cs)
    assert {frozenset(c) for c in cs}=={frozenset(w for w in V if bool(w&i)==b) for b in (0,1)}
    cube_checks+=1

# In the original unsymmetric chart, exact disjoint star edges give a
# lower bound for every active subset of centers in each parity/copy.
arcs=((0,8,8),(9,13,4),(4,6,2),(10,11,1))
centers={}
for src,dst,i in arcs:
    centers[src]=i
    centers[dst]=i
chosen={0:12,9:15,10:3,6:5,4:7,8:2,13:1,11:14}
old_checks=0
for P in (0,1):
    V=[w for w in words if parity(w)==P]
    C=[w for w in V if w in centers]
    assert len(set(C)|{chosen[w] for w in C})==8
    for A in product((False,True),repeat=4):
        active=[w for w,b in zip(C,A) if b]
        E=[{w,w^centers[w]^j} for w in active for j in bits if j!=centers[w]]
        assert all({w,chosen[w]} in E for w in active)
        assert len(covers(V,E)[0])==len(active)
        old_checks+=1

plans=(("col",0,("alpha",)),("dual",1,("alpha","beta")),
       ("joint",0,("alpha","beta")))
perm_checks=face_checks=0
for ps in permutations(bits):
    sigma=dict(zip(bits,ps))
    def act(w): return sum(sigma[i] for i in bits if w&i)
    for name,b,roles in plans:
        for i in bits:
            pins={w for w in words if bool(w&i)==b}
            assert {act(w) for w in pins}=={w for w in words if bool(w&sigma[i])==b}
            # Fixed-chart equivariant two-root choice, in the chosen direction.
            small={0,15^i} if b==0 else {15,i}
            assert {act(w) for w in small}==({0,15^sigma[i]} if b==0 else {15,sigma[i]})
            perm_checks+=1
for k in (2,3,4):
    for S in combinations(bits,k):
        mask=sum(S)
        for sheet in words:
            if sheet&mask: continue
            U=[w for w in words if w&(15^mask)==sheet]
            assert len(U)==2**k
            for i in S:
                for name,b,roles in plans:
                    pins={w for w in U if bool(w&i)==b}
                    assert len(pins)==2**(k-1)
                    for w in U:
                        if w in pins: continue
                        assert any((w^i^j) in pins for j in S if j!=i)
                    face_checks+=1

# Field rank for graph observation rows, plus exact determinant of a
# spanning tree + odd edge in each unpinned component.
def rk_mod(rows,n,p):
    pivot={}
    for row in rows:
        a=[x%p for x in row]
        for i in range(n):
            if a[i] and i in pivot:
                t=a[i]
                a=[(x-t*y)%p for x,y in zip(a,pivot[i])]
            elif a[i]:
                t=pow(a[i],-1,p)
                pivot[i]=[(x*t)%p for x in a]
                break
    return len(pivot)


def det(A):
    A=[list(map(Fraction,r)) for r in A]
    ans=Fraction(1)
    for i in range(len(A)):
        row=next((k for k in range(i,len(A)) if A[k][i]),None)
        if row is None:return 0
        if row!=i:A[i],A[row]=A[row],A[i];ans=-ans
        ans*=A[i][i]
        for j in range(i+1,len(A)):
            c=A[j][i]/A[i][i]
            for t in range(i,len(A)):A[j][t]-=c*A[i][t]
    return ans


for k in (2,3,4):
    V=tuple(range(1<<k))
    moves=tuple((1<<i)^(1<<j) for i,j in combinations(range(k),2))
    E=[(w,w^g) for w in V for g in moves if w< w^g]
    R=[tuple(int(w in e) for w in V) for e in E]
    assert rk_mod(R,len(V),2)==len(V)-2
    assert rk_mod(R,len(V),3)==len(V)-(2 if k==2 else 0)
    if k>=3:
        for P in (0,1):
            W=[w for w in V if parity(w)==P]
            e=[ab for ab in E if ab[0] in W]
            T=[ab for ab in e if ab[0]==W[0]][:2]
            assert set(T[0])&set(T[1])=={W[0]}
            seen=set().union(*map(set,T))
            odd=next(ab for ab in e if set(ab)==seen-{W[0]})
            while len(seen)<len(W):
                ab=next(ab for ab in e if len(set(ab)&seen)==1)
                T.append(ab)
                seen.update(ab)
            assert abs(det([[int(w in ab) for w in W] for ab in T+[odd]]))==2

for k in (1,2,3):
    U=[w for w in words if w>=0 and w<2**k]
    E=[(w,w^i^j) for w in words for i,j in combinations(bits,2) if w<w^i^j]
    observed=[tuple(int(w in e) for w in U) for e in E]
    assert rk_mod(observed,len(U),2)==len(U)

source,dual_count,common=5616,11232,11232
assert (source,dual_count,common)==(4*702*2,4*702*4,4*702*4)
assert (22464,44928)==(4*702*8,4*702*16)
assert Fraction(22464,240000)==Fraction(936,10000)
assert Fraction(44928,240000)==Fraction(1872,10000)
print(f"{cube_checks} exact Q3 minimum covers; {old_checks} original-lane cover checks; "
      f"{perm_checks} S4 pin checks; {face_checks} supported-face recovery checks; "
      "three graph ranks and exact odd-cycle torsion; common column/dual counts")
