#!/usr/bin/env python3
"""Exact controls for AP27BY; rational score cells are not a Gaussian model."""
from itertools import permutations, product
from fractions import Fraction as Q

# Work in units of delta on the honestly shifted active/marker bars.
err=Q(1,500)
assert err<Q(1,8)
assert Q(1,4)<Q(1,2)-err<Q(1,2)+err<Q(3,4)
assert 1<Q(3,2)-err<Q(3,2)+err<Q(7,4)
assert Q(1,2)+Q(1,1000)-Q(1,8)==Q(376,1000)
assert Q(51,100)/(Q(65,100)+3*(1-Q(2,20)))<Q(1,5)
assert Q(49,100)>Q(3,40)
print("exact signed true-cut, positive full-target and overlapping-strip margins passed")

xs=tuple(Q(i,3) for i in (-3,-2,-1,1,2,3))
points=tuple(product((Q(1,5),Q(1,4),Q(1,2),Q(3,4),Q(1),Q(3,2),Q(7,4)),
                     (-Q(1,1000),Q(0),Q(1,1000)),(-Q(1,1000),Q(1,1000))))
def flags(point,x):
    beta,xi,om=point
    return (beta>=-om-xi-x/2,beta>=-om+xi+3*x/2)
avail={p:{x:flags(p,x) for x in xs+(Q(0),)} for p in points}
checks=0
for order in permutations(xs):
    for p in points:
        yes=(True,True)
        count=0
        assert avail[p][Q(0)]==yes
        seen=[]
        for x in order:
            new=tuple(a and b for a,b in zip(yes,avail[p][x]))
            if all(yes) and not all(new):
                count+=1
                seen.append(x)
            yes=new
        direct=tuple(all(avail[p][x][i] for x in xs) for i in range(2))
        assert yes==direct and count==int(not all(direct))
        lo=avail[p][min(xs)][0]
        hi=avail[p][max(xs)][1]
        assert direct==(lo,hi)
        checks+=1
assert set(tuple(all(avail[p][x][i] for x in xs) for i in range(2)) for p in points) >= {(False,False),(True,False),(True,True)}
print(checks,"exact actual signed-maximum / first-deletion mesh controls passed")

hvec=(2,1,-3,3)
def coords(z,k):return (z+2*k,z+k,-3*k,3*k)
def synthesis(c):
    u,v,s,t=c
    return (u+v+s,s+t,3*v+s)
def repair(c,j):
    k=c[0]-c[1]
    return tuple(a-j*k*b for a,b in zip(c,hvec))
assert synthesis(hvec)==(0,0,0)
pc=0
for p,depth in ((2,1),(2,3),(3,1),(3,2),(3,3),(7,1),(7,3)):
    n=p**depth
    values=range(n)
    pp={3*k%n for k in values}
    ff={k for k in values if 3*k%n==0}
    assert len(pp)==p**(max(depth-int(p==3),0))
    assert len(ff)==p**min(depth,int(p==3))
    assert len(pp)*len(ff)==n
    for z,k,mask in product(range(-4,5),range(-5,6),((1,1),(0,1),(1,0),(0,0))):
        c=coords(z,k)
        observed=tuple(a%n==0 or bool(legal) for a,legal in zip(c[2:],mask))
        assert all(observed)==(all(mask) or k%n in ff)
        d=repair(c,int(not all(mask)))
        assert synthesis(d)==synthesis(c)==(2*z,0,3*z)
        assert repair(d,int(not all(mask)))==d
        assert all((legal or a==0) for a,legal in zip(d[2:],mask))
        pc+=1
print(pc,"exact primitive integer full-marker repair and paid/fresh depth controls passed")

for z in range(-10,11):
    for k in range(-20,21):
        c=coords(z,k)
        assert sum(a*a for a in c)==2*z*z+6*z*k+23*k*k
        assert Q(sum(a*a for a in c))>=Q(37,23)*z*z
    c=coords(z,-Q(3,23)*z)
    assert sum(a*a for a in c)==Q(37,23)*z*z
    assert sum(a*a for a in repair(c,1))==2*z*z
print("exact boxed four-word real least and prescribed-repair constant passed")

def matgram(B,ds):
    return tuple(tuple(sum(ds[k]*B[k][i]*B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))
def det(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def rnk(a):return 2 if det(a) else int(any(v for row in a for v in row))
def sub(a,b):return tuple(tuple(a[i][j]-b[i][j] for j in range(2)) for i in range(2))
alphas=((1,1),(1,0),(0,1),(0,0))
shell=0
for old,new in product(tuple(product(alphas,repeat=2)),repeat=2):
    if any(b>a for oo,nn in zip(old,new) for a,b in zip(oo,nn)):continue
    nd=sum(sum(a-b for a,b in zip(oo,nn)) for oo,nn in zip(old,new))
    move=sum(all(a) and not all(b) for a,b in zip(old,new))
    d0=tuple(Q(37,23) if all(t) else Q(2) for t in old)
    d1=tuple(Q(37,23) if all(t) else Q(2) for t in new)
    for a,b in product(range(-3,4),repeat=2):
        B=((1,a),(b,1+a*b))
        assert det(B)==1
        g0,g1=matgram(B,d0),matgram(B,d1)
        diff=sub(g1,g0)
        assert min(diff[0][0],diff[1][1],det(diff))>=0
        assert rnk(diff)==move<=nd
        assert det(g1)/det(g0)==Q(46,37)**move<=Q(5,4)**nd
        shell+=1
print(shell,"exact mixed-basis shell rank, primitive overlap and coarea controls passed")
