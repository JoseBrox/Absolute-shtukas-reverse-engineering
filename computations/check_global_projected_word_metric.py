#!/usr/bin/env python3
"""Actual CP396 word masks, weighted image torsion, and least-norm fixtures."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from pathlib import Path
from runpy import run_path
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

D=run_path(str(Path(__file__).with_name('check_tag_mixed_global_grade_record.py')))
ids,tags,probe,at=(D[k] for k in ('ids','tags','probe','at'))

def build(edges,weights,release=None,extra=()):
    pins={}
    for (s,i),(a,b) in zip(edges,weights):
        for j in (0,1):
            pins[s,i,j]=int(j<a)
            pins[i,s,j]=int(j<b)
    if release is not None: del pins[release]
    pins.update(extra)
    family=[probe(s,i,b,1 if e else -1) for (s,i,b),e in pins.items()]
    for d in tags:
        s=d[0]
        allT={(i,b) for i in ids if i!=s for b in (0,1)}
        found={}
        for flags in family:
            T,P=at(d,*flags)
            missing=allT-set(T)
            assert len(missing)<=1
            if missing:
                (i,b),=missing
                found[s,i,b]=int(P==(i,b))
        assert found=={k:v for k,v in pins.items() if k[0]==s}
    words=[{s} for s in ids]+[set(e) for e in combinations(ids,2)]
    visible={tuple(sorted(W)) for W in words if any(set(e)<=W for e in edges)}
    assert visible=={tuple(sorted(e)) for e in edges}
    rows=[]; frees=[]
    for s,i in edges:
        z=dict.fromkeys(ids,0); r=0
        for a,b in [(s,i),(i,s)]:
            for j in (0,1):
                if (a,b,j) not in pins: r+=1
                else: z[a]+=pins[a,b,j]
        rows.append([z[k] for k in ids]); frees.append(r)
    multiplicities=[1+sum(e for (s,i,j),e in pins.items() if s==u) for u in ids]
    return sp.Matrix(rows),frees,multiplicities

def invariants(A):
    B=smith_normal_form(A,domain=ZZ)
    return tuple(abs(int(B[i,i])) for i in range(min(B.shape)) if B[i,i])

def check_mod(A,expected,moduli):
    assert invariants(A)==expected
    rows=[tuple(map(int,A.row(i))) for i in range(A.rows)]
    for q in moduli:
        reached={tuple(sum(a*b for a,b in zip(row,x))%q for row in rows)
                 for x in product(range(q),repeat=A.cols)}
        index=q**(A.rows-len(expected))
        for d in expected: index*=gcd(d,q)
        assert len(reached)*index==q**A.rows

tri=[(0,1),(1,2),(2,0)]
cyc=[(0,1),(1,2),(2,3),(3,0)]
for edges,w,sv,qs in [(tri,[(1,1)]*3,(1,1,2),(2,4,8)),
                      (tri,[(2,1),(2,1),(1,1)],(1,1,5),(5,10)),
                      (cyc,[(2,1)]*3+[(1,1)],(1,1,1,7),(2,7)),
                      (cyc,[(2,1)]*4,(1,1,1,15),(3,5,15)),
                      (tri+[(2,3)],[(2,2)]*3+[(0,2)],(2,2,2,4),(2,4))]:
    M,F,_=build(edges,w)
    assert F==[0]*len(edges)
    check_mod(M[:,:len(edges)],sv,qs)

dy=[(2,1)]*3+[(2,0)]
B,F,W=build(cyc,dy)
assert F==[0]*4 and W==[3,4,4,4]
assert B==sp.Matrix([[2,1,0,0],[0,2,1,0],[0,0,2,1],[0,0,0,2]])
check_mod(B,(1,1,1,16),(2,3,4,8,16))
K,F,_=build(cyc,dy,(3,0,0))
assert F==[0,0,0,1] and invariants(K[:3,:])==(1,1,1)

def dN(n,t):
    q,r=divmod(t,n)
    return n*q*q+r*(2*q+1)
def convex(t,n):
    k=abs(t); dp={0:0}
    for _ in range(n):
        X={}
        for x,v in dp.items():
            for j in range(-k,k+1):
                w=x+j
                X[w]=min(X.get(w,v+j*j),v+j*j)
        dp=X
    return dp[t]
for n in (6,12,18,24):
    for t in range(-12,13):
        assert dN(n,t)==convex(t,n)
def cost(src,w,integral=False):
    return sum(c*dN(6,int(a)) for a,c in zip(src,w)) if integral else sum(Q(c,6)*a*a for a,c in zip(src,w))

A2,F,W2=build(tri,[(2,1)]*3)
A2=A2[:,:3]
assert A2==sp.Matrix([[2,1,0],[0,2,1],[1,0,2]]) and W2==[4,4,4,1]
check_mod(A2,(1,1,9),(3,9,27))
assert invariants(6*A2)==(6,6,54) and (A2.inv()/6)[0,2]==sp.Rational(1,54)
y=sp.Matrix([0,0,3])
assert tuple(A2.inv()*y)==(sp.Rational(1,3),sp.Rational(-2,3),sp.Rational(4,3))
for mod,expect in [(3,True),(9,False),(27,False)]:
    got=any((2*a+b)%mod==(2*b+c)%mod==0 and (a+2*c-3)%mod==0
            for a,b,c in product(range(mod),repeat=3))
    assert got==expect
assert cost([3]*3,[4]*3,True)-cost([3]*3,[4]*3)==18
for yp,yq,wanted in [([4,5,6],[6,5,4],6),([5,4,3,3],[5,3,3,4],Q(14,3))]:
    M=A2 if len(yp)==3 else build(cyc,[(2,1)]*4)[0]
    v1=M.inv()*sp.Matrix(yp); v2=M.inv()*sp.Matrix(yq)
    assert any(v.q>1 for v in v1) and all(v.q==1 for v in v2)
    assert cost(v1,[4]*len(yp))==cost(v2,[4]*len(yp))==wanted
A3,F,W3=build(tri,[(2,1)]*3,(2,0,0))
assert F==[0,0,1] and W3==[4,4,3,1]
t=sp.Symbol('t',real=True)
x=sp.Matrix([t,-2*t,4*t,0])
assert tuple(A3*x)==(0,0,5*t)
R=sp.expand(sum(W3[i]*x[i]**2 for i in range(3))+(3-(A3*x)[2])**2)/6
assert sp.expand(R-(93*t*t-30*t+9)/6)==0
crit=sp.solve(sp.diff(R,t),t)
assert crit==[sp.Rational(5,31)] and R.subs(t,crit[0])==sp.Rational(34,31)

A,F,W=build([(0,1)],[(2,1)],extra=[((1,i,b),1) for i in (2,3) for b in (0,1)])
assert list(A)==[2,1,0,0] and F==[0] and W==[3,6,1,1]
assert cost([Q(4,9),Q(1,9)],[3,6])==Q(1,9)
assert cost([0,1],[3,6],True)==6
assert all(cost([j,1-2*j],[3,6],True)>=6 for j in range(-12,13))
print('Actual shared-clock pin families: Smith and residue tests; norm aliases, sharp one-word ratio, primitive releases and 100 exact balancing controls.')

# The unused source can be anchored by two actual selective stages.
F3,G3=probe(3,0,0,1),probe(3,0,0,-1)
for d in tags:
    FT,FP=at(d,*F3); GT,GP=at(d,*G3)
    assert FT==GT and (FP,GP)==(((0,0),None) if d[0]==3 else (None,None))
# Sharp finite comparison for the weighted square.
det15=build(cyc,[(1,2)]*4)[0]
assert invariants(det15)==(1,1,1,15)
Y=sp.symbols('y0:4')
x=det15.inv()*sp.Matrix(Y)
form=sp.expand(-15*x[0])
assert form==Y[0]-2*Y[1]+4*Y[2]-8*Y[3]
print('Sharp dyadic/triadic and odd images use actual common-grade marks.')
