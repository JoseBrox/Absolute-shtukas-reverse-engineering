#!/usr/bin/env python3
"""Exhaustive exact controls for the n=2 singleton-tap extraction, not for signed W scores."""
from itertools import combinations, product
from fractions import Fraction as Q

def dot(a,b): return (a&b).bit_count()%2
def ch(a,b): return (-1)**dot(a,b)
def site(a,b): return a+4*b
def pi(i,g):
    x,y= g%4,g//4
    return (x,y,x^y)[i]
def det(A):
    if not A: return 1
    return sum((-1)**j*t*det([row[:j]+row[j+1:] for row in A[1:]]) for j,t in enumerate(A[0]))
def tr(A): return list(map(list,zip(*A)))
def mul(A,B): return [[sum(x*y for x,y in zip(i,j)) for j in tr(B)] for i in A]
def ip(a,b): return sum(x*y for x,y in zip(a,b))
def cosets(K): return sorted({tuple(sorted(x^k for k in K)) for x in range(16)})
def ann(K): return tuple(y for y in range(16) if all(dot(x,y)==0 for x in K))

D=[{site(a,0) for a in range(4)},{site(0,a) for a in range(4)},{site(a,a) for a in range(4)}]
for h in range(1,16):
    assert not any(0 not in C and all(set(C)&d for d in D) for C in cosets((0,h)))
planes={tuple(sorted((0,u,v,u^v))) for u,v in combinations(range(1,16),2)}
visible=0; singleton=0; minor_controls=0
for K in planes:
    H=ann(K); reps=[c[0] for c in cosets(H)]; assert len(H)==len(reps)==4
    for C in cosets(K):
        fits=[set(C)&d for d in D]
        if 0 in C or not all(fits): continue
        visible+=1
        assert sum(len(s) for s in fits) in (3,4)
        if all(len(s)==1 for s in fits):
            singleton+=1
            assert len(set(C)-set.union(*fits))==1
        for js in combinations(reps,3):
            for cs in combinations(C,3):
                assert abs(det([[ch(a,j) for a in cs] for j in js]))==4
                minor_controls+=1
K=(0,site(1,2),site(2,3),site(3,1)); H=ann(K)
a=[site(1,0),site(0,2),site(3,3),site(2,1)]; J=[site(0,0),site(1,0),site(2,0)]
V=[[ch(x,j) for j in J] for x in a]
assert V==[[1,-1,1],[1,1,1],[1,-1,-1],[1,1,-1]]
assert all(ch(a[0],h)==ch(x,h) for x,h in product(a,H))
assert any(ch(a[0],h)==-1 for h in H)
assert set(a)-set.union(*D)=={a[3]}
assert det(V[:3])==-4
W=[(v[0]+v[2],v[1]+v[2]) for v in V[:3]]
assert W==[(2,0),(2,2),(0,-2)] and all(abs(det(list(z)))==4 for z in combinations(W,2))
for i,j,z in product(range(3),range(3),range(4)):
    root=[h for h in H if pi(i,J[j]^h)==z]
    assert len(root)==1
    ti=(1,2,3)[i]
    assert ch(a[0],root[0])==ch(ti,z)*V[i][j]
assert [ip(w,V[3]) for w in V[:3]]==[-1,1,1]
G=[[4*(ip(x,y)-Q(ip(x,V[3])*ip(y,V[3]),3)) for y in V[:2]] for x in V[:2]]
Ginv=[[Q(1,16)*c for c in row] for row in [[2,-1],[-1,2]]]
assert G==[[Q(32,3),Q(16,3)],[Q(16,3),Q(32,3)]] and mul(G,Ginv)==[[1,0],[0,1]]
assert G[0][0]*mul(mul([[1,1]],Ginv),[[1],[1]])[0][0]==G[1][1]*Ginv[1][1]==Q(4,3)
E,F=[[1,1],[0,0]],[[0,0],[0,1]]
assert mul(F,E)==[[0,0],[0,0]] and mul(E,F)==[[0,1],[0,0]]
print(f"15 index-two obstructions; {len(planes)} index-four subgroups, {visible} triple-visible sectors ({singleton} singleton triples); {minor_controls} Walsh minors PASS.")
print("36 literal forward fiber tests; exact raw tap quotient, mod-3 crossing, common real metric, and obstruction to preserving all readouts PASS.")
