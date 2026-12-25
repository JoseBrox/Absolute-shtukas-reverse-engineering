#!/usr/bin/env python3
"""Exact controls for overlapping pairs on the actual original marker."""
from fractions import Fraction as Q
from itertools import product
from random import Random

# Normalize the narrow real score margins by delta; original W level
# and genuine same-frame hypotheses are analytic, not digitized Gaussian data.
bounds={"L":-Q(17,20),"R":Q(0),"H":-Q(1,2)}
fam={"A":Q(-1),"B":Q(0),"C":Q(1)}
expected={
    "L": {"A":(False,True),"B":(True,True),"C":(True,True)},
    "R": {"A":(True,True),"B":(True,True),"C":(True,False)},
    "H": {"A":(False,True),"B":(True,True),"C":(True,False)},
}
tested=0
for b,xi,om,alpha,name in product(bounds,(-Q(1,1000),Q(1,1000)),
        (-Q(1,1000),Q(1,1000)),(Q(899,1000),Q(901,1000)),fam):
    zz=bounds[b]+xi
    x=fam[name]
    have=(alpha>=-om-zz-x/2,alpha>=-om+zz+3*x/2)
    assert have==expected[b][name]
    tested+=1
assert Q(51,100)/(Q(65,100)+3*(1-Q(2,20)))<Q(1,5)
assert Q(49,100)>Q(3,40)
assert 2*Q(78,100)>1  # Z0−t0>(.78*N−1)/(N−2)>.78 for every N≥20
assert Q(215,1000)<Q(45,100)
for j in bounds:
    def both(f):
        return tuple(all(expected[j][a][s] for a in f) for s in (0,1))
    print("CC true boxed optional tags",j,both("AB"),both("BC"),both("ABC"))
print(tested,"exact overlap score-corner controls passed")

h=(2,1,-3,3)
def synth(x):
    u,v,s,t=x
    return (u+v+s,s+t,3*v+s)
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def length(a):return sum(x*x for x in a)
def mul(t,b):return tuple(t*x for x in b)
patt={"L":((3,2,0,3),(1,1,3,0),(5,3,6)),
      "R":((1,0,0,3),(-1,-1,3,0),(1,3,0))}
assert synth(h)==(0,0,0)
for k,(minus,plus,w) in patt.items():
    assert synth(minus)==synth(plus)==w
    assert add(plus,h)==minus and add(minus,neg(h))==plus
    assert (w[2]-w[0]==1) if k=="L" else (w[0]==1)
assert tuple(length(t) for d in patt.values() for t in d[:2])==(22,11,10,11)
assert Q(2*1**2-6*1+27,5)==Q(23,5)
assert Q(2*5**2-6*5+27,5)==Q(47,5)
print("exact full literal ordinary sections, h repairs and pair energy constants passed")

def det(A):
    a=[list(map(Q,row)) for row in A]
    out=Q(1)
    for i in range(len(a)):
        z=next((k for k in range(i,len(a)) if a[k][i]),None)
        if z is None:return Q(0)
        if i!=z:a[i],a[z]=a[z],a[i];out=-out
        x=a[i][i];out*=x
        for j in range(i+1,len(a)):
            y=a[j][i]/x
            for k in range(i,len(a)):
                a[j][k]-=y*a[i][k]
    return out

def gram(mats):
    q=len(mats[0][0])
    rows=[row for a in mats for row in a]
    return tuple(tuple(sum(row[i]*row[j] for row in rows) for j in range(q)) for i in range(q))
def build(rl,rr,F,rng):
    r=rl+rr
    U=[];V=[];S=[];T=[]
    for i in range(r):
        xi=5 if i<rl else 1
        mark="L" if i<rl else "R"
        allowed=tuple(all(expected[mark][a][j] for a in F) for j in (0,1))
        s=([0]*r if not allowed[0] else
           [3*(i==j) for j in range(r)] if not allowed[1] else [rng.randint(-5,5) for j in range(r)])
        t=[3*(i==j)-s[j] for j in range(r)]
        assert allowed[1] or not any(t)
        u=[rng.randint(-7,7) for j in range(r)]
        v=[xi*(i==j)-s[j]-u[j] for j in range(r)]
        U.append(u);V.append(v);S.append(s);T.append(t)
    return U,V,S,T
rng=Random(270303); cases=0
for rl,rr,F in product(range(1,5),range(1,5),("AB","BC","ABC")):
    bound=(22**rl*Q(23,5)**rr if F=="AB" else
           Q(47,5)**rl*11**rr if F=="BC" else 22**rl*11**rr)
    for _ in range(32):
        U,V,S,T=build(rl,rr,F,rng)
        if F!="BC":
            D=tuple(tuple(U[i][j]-V[i][j] for j in range(rl)) for i in range(rl))
            assert int(det(D))%2==1
        assert det(gram((U,V,S,T)))>=bound
        cases+=1
    assert Q(11,10)**rr>1 and 2**rl>1
print(cases,"exact mixed-section parity determinant/actual pair-bound controls passed")

raw=0
for p,depth in ((2,1),(2,3),(3,1),(3,2),(3,3),(7,1),(7,2)):
    n=p**depth
    for z in range(n):
        visible=all(c%n==0 for c in add(mul(z,patt["R"][2]),(-z,0,0)))
        assert visible==(3*z%n==0)
        assert synth(mul(z,patt["R"][0]))==synth(mul(z,patt["R"][1]))==mul(z,patt["R"][2])
        for a,b,w in patt.values():
            assert synth(mul(z,a))==synth(mul(z,b))==mul(z,w)
        raw+=1
    assert sum(3*z%n==0 for z in range(n))==p**min(depth,int(p==3))
print(raw,"exact same full target raw and hostile first/deep tests passed")
