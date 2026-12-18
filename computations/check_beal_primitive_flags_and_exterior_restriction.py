#!/usr/bin/env python3
"""Exact controls for common unimodular lifts and signed-graph Fitting ideals."""
from itertools import combinations, product
from math import gcd


def matmul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*B)) for r in A)


def e12(t): return ((1,t),(0,1))
def e21(t): return ((1,0),(t,1))

def rem(A,m):
    return tuple(tuple(x % m for x in r) for r in A)


def d2(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def lift_sl2(A,m):
    (a,b),(c,d) = A
    t = next(t for t in range(m) if gcd(a+t*c,m)==1)
    u = (a+t*c)%m
    v = pow(u,-1,m)
    B = rem(matmul(e12(t),A),m)
    s = (-B[1][0]*v)%m
    C = rem(matmul(e21(s),B),m)
    r = (-C[0][1]*u)%m
    assert rem(matmul(e12(r),C),m) == ((u,0),(0,v))
    # w(u)w(-1) -> diag(u,u^-1), and all factors lift individually.
    factors = (e12(-t),e21(-s),e12(-r),
               e12(u),e21(-v),e12(u),e12(-1),e21(1),e12(-1))
    L = ((1,0),(0,1))
    for f in factors:
        L=matmul(L,f)
    assert d2(L)==1 and rem(L,m)==A
    return L


sl_counts={}
for m in (6,8,15):
    sl_counts[m]=0
    for a,b,c,d in product(range(m), repeat=4):
        A=((a,b),(c,d))
        if d2(A)%m == 1:
            lift_sl2(A,m)
            sl_counts[m]+=1
assert all(gcd(v,15)>1 for v in (3,5))
lift_sl2(((3,1),(5,2)),15)  # Unit-free first column, determinant one.


def det(A):
    if not A: return 1
    return sum((-1)**j*x*det(tuple(r[:j]+r[j+1:] for r in A[1:]))
               for j,x in enumerate(A[0]) if x)


def determinantal_gcd(cols,n,k):
    g=0
    for cs in combinations(cols,k):
        for rs in combinations(range(n),k):
            A=tuple(tuple(c[r] for c in cs) for r in rs)
            g=gcd(g,det(A))
            if g==1: return 1
    return g


def graph_formula(n, edges, pins):
    adj=[[] for _ in range(n)]
    for i,j,s in edges:
        adj[i].append((j,-s)); adj[j].append((i,-s))
    signs={}
    comps=pinned=unbalanced=0
    for i in range(n):
        if i in signs: continue
        comps+=1
        verts=[i]
        signs[i]=1
        bad=False
        for a in verts:
            for b,d in adj[a]:
                s=signs[a]*d
                if b not in signs: signs[b]=s; verts.append(b)
                elif signs[b]!=s: bad=True
        if set(verts).intersection(pins): pinned+=1
        elif bad: unbalanced+=1
    r=n-comps+pinned
    return [1 if k<=r else 2**(k-r) if k<=r+unbalanced else 0
            for k in range(1,n+1)]


def graph_cols(n,edges,pins):
    return ([tuple((k==i)+s*(k==j) for k in range(n)) for i,j,s in edges]
            + [tuple(int(k==a) for k in range(n)) for a in pins])


graph_count=restriction_count=0
n=3
possible_pairs=[(i,j) for i in range(n) for j in range(i,n)]
for cfg in product((-1,0,1), repeat=len(possible_pairs)):
    edges=[(i,j,s) for (i,j),s in zip(possible_pairs,cfg) if s]
    for pin_bits in product((0,1),repeat=n):
        pins=[i for i in range(n) if pin_bits[i]]
        cols=graph_cols(n,edges,pins)
        assert [determinantal_gcd(cols,n,k) for k in range(1,n+1)] == graph_formula(n,edges,pins)
        graph_count+=1
        # Test all literal coordinate projections when original graph has no pin,
        # so each new pin is detected exactly from a boundary edge.
        if pins: continue
        for mask in product((0,1),repeat=n):
            idx=[i for i in range(n) if mask[i]]
            images=[tuple(c[i] for i in idx) for c in cols]
            e=[(idx.index(i),idx.index(j),s) for i,j,s in edges if i in idx and j in idx]
            p=[idx.index(i if i in idx else j) for i,j,s in edges
                if (i in idx)!=(j in idx)]
            assert [determinantal_gcd(images,len(idx),k) for k in range(1,len(idx)+1)] == graph_formula(len(idx),e,p)
            restriction_count+=1

# Small finite controls for three-row and conormal distinctions.
rows=[(1,0),(0,1),(1,1)]
assert all(abs(det(pair))==1 for pair in combinations(rows,2))
tri=graph_cols(3,[(0,1,1),(0,2,1),(1,2,1)],[])
assert [determinantal_gcd(tri,3,k) for k in (1,2,3)]==[1,1,2]
for p,h in product((2,3,5,7),range(1,8)):
    # Multiplication by epsilon+p^h in the (1,epsilon) basis.
    assert det(((p**h,0),(1,p**h)))==p**(2*h)
    assert det(((0,0),(1,0)))==0
    # Same rational conormal support, different integral ideals at depth h.
    assert determinantal_gcd([(0,p**h),(0,0)],2,1)==p**h
    assert determinantal_gcd([(0,p**(h+1)),(0,0)],2,1)==p**(h+1)

print(f"SL2 lifts {sl_counts}; {graph_count} signed loop/pin graphs; "
      f"{restriction_count} literal restrictions; 28 conormal depth checks")
