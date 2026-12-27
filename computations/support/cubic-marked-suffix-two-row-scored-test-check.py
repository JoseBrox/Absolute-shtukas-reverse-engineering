#!/usr/bin/env python3
"""Independent exact controls for the tagged four-column, two-row AP observer."""
from itertools import product,combinations
from fractions import Fraction as Q
from math import isqrt

B=((1,0),(0,1),(1,1),(1,2))
pairs=list(combinations(range(4),2))
def det(a,b):
    return a[0]*b[1]-a[1]*b[0]
def rank(s):
    return int(bool(s))+int(any(det(B[i],B[j]) for i,j in combinations(s,2)))
for k in range(16):
    s=[i for i in range(4) if k>>i&1]
    assert rank(s)==min(2,len(s))
assert [det(B[i],B[j]) for i,j in pairs]==[1,1,2,-1,-1,1]

seen=set()
for a,b,r,d in product(range(-4,5),repeat=4):
    t=(d+a+b+r,d+a,d+b,d+r)
    s=a+b+r+2*d
    ps={(i,j):t[i]+t[j] for i,j in pairs}
    assert sorted(ps.values())==sorted(s+z for z in (a,-a,b,-b,r,-r))
    truth=max(ps.values())
    assert truth==s+max(abs(a),abs(b),abs(r))
    cuts=sorted(set(t)|{0})
    integ=0
    for x,y in zip(cuts,cuts[1:]):
        z=Q(x+y,2)
        act=[i for i in range(4) if t[i]>=z]
        integ+=(y-x)*(rank(act)-2*int(z<0))
    assert integ==truth
    if sum(z==truth for z in ps.values())==1:
        seen.update(k for k,v in ps.items() if v==truth)
    for skip in (1,2,3):
        part={0,skip}
        lim=max(v for (i,j),v in ps.items() if (i in part)!=(j in part))
        xr=[abs(a),abs(b),abs(r)]
        del xr[skip-1]
        assert lim==s+max(xr)
assert seen==set(pairs)
print("16 active sets, all six minors and winning bases; 6561 exact rank-integral/score/split controls")

# Original actual head operation, separating the finite raw read from geometry.
def bit(i,k):
    return bool(i&(1<<k))
def raisebit(v,k,reverse=False):
    return tuple(v[i^(1<<k)] if bit(i,k)!=reverse else 0 for i in range(len(v)))
def add(*t):
    return tuple(map(sum,zip(*t)))
def sc(v,c):
    return tuple(c*x for x in v)
def U(v):
    return add(raisebit(v,0),raisebit(v,1),raisebit(raisebit(v,0),1))
def S(v):
    lo,hi=v[:8],v[8:]
    left=add(raisebit(lo,0),raisebit(raisebit(lo,1),0,True))
    return left+add(U(lo),U(hi),sc(left,-1))
def F(v):
    return add(S(v),raisebit(v,2),S(raisebit(v,2)))
def E(v):
    return tuple(Q(a+b,2) for a,b in zip(v[:8],v[8:]))
def ell(v):
    m=[sum((-1)**((i^j).bit_count())*v[j] for j in range(8) if i&j==j) for i in range(8)]
    return m[2]-m[3]-m[6]+Q(m[5]+m[7],2)
v=F(F(F((1,)*16))); old=F(v)
assert E(v)==(0,)*7+(6,) and not any(E(old))
for h in range(1,19):
    H=sc(v,3**(h-1))
    mark=ell(E(H))/3**h
    assert mark==1
    assert tuple(tuple(mark*x for x in b) for b in B)==B
print("same actual divided head normalizes all four branch copies to 1 through depths 1..18")

def sqrt_bounds(x,n=42):
    den=10**n
    q=isqrt(x.numerator*den*den//x.denominator)
    assert Q(q,den)**2<=x<Q(q+1,den)**2
    return Q(q,den),Q(q+1,den)
def root_pair(a):
    return sqrt_bounds(a[0])[0],sqrt_bounds(a[1])[1]
def at(x,k=56):
    assert 0<x<1 and k%2==0
    s=sum((Q((-1)**i,2*i+1)*x**(2*i+1) for i in range(k)),Q(0))
    return s,s+x**(2*k+1)/Q(2*k+1)
def interval_at(a):
    return at(a[0])[0],at(a[1])[1]
def mul(a,b):
    assert a[0]>=0 and b[0]>=0
    return a[0]*b[0],a[1]*b[1]
def div(a,b):
    assert a[0]>=0 and b[0]>0
    return a[0]/b[1],a[1]/b[0]
def sci(a,s):
    return s*a[0],s*a[1]
def di(a,b):
    return a[0]-b[1],a[1]-b[0]
def ai(a,b):
    return a[0]+b[0],a[1]+b[1]
def show(label,a,d=12):
    den=10**d
    l=a[0].numerator*den//a[0].denominator
    u=(a[1].numerator*den+a[1].denominator-1)//a[1].denominator
    assert u-l<=2
    fmt=lambda x:f"{x//den}.{x%den:0{d}d}"
    print(f"{label}: ({fmt(l)}, {fmt(u)})")
a,b=at(Q(1,5)),at(Q(1,239))
pi=di(sci(a,16),sci(b,4))
k=48
loglo=sum((2*Q(1,3)**(2*i+1)/Q(2*i+1) for i in range(k)),Q(0))
loghi=loglo+2*Q(1,3)**(2*k+1)/(Q(2*k+1)*(1-Q(1,9)))
sig=root_pair((loglo,loghi))
sqrt2,sqrt5=sqrt_bounds(Q(2)),sqrt_bounds(Q(5))
F2=mul(sqrt2,interval_at(div((Q(1),Q(1)),sqrt2)))
F5=mul(sqrt5,interval_at(div((Q(1),Q(1)),sqrt5)))
delta=mul(div(sci(sig,4),pi),mul(root_pair(div((Q(2),Q(2)),pi)),di(F5,F2)))
deleted=div(sci(sig,4),root_pair(pi))
assert delta[0]>0
show("retained two-row value",ai(deleted,delta))
show("full r deletion / best fixed two-switch split",deleted)
show("strict two-row excess",delta)
