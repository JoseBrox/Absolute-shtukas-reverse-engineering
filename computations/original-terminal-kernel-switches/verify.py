#!/usr/bin/env python3
"""Exact BJ genuine switch margin, primitive kernel, and fixed-form controls."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import gcd, isqrt

b=Q(1,48000)
s=b/1000
assert (Q(2,3)-2*b)/(Q(5,2)+2*b)>Q(1,4)
assert (Q(2,3)+2*b)/(Q(5,2)-2*b)<Q(1,3)
assert 2*Q(4,3)==Q(8,3)
assert Q(4,3)*2==Q(8,3)
assert Q(1,2)*Q(8,3)==Q(4,3)

def interp(x, marks, vals):
    for i in range(len(marks)-1):
        p,q=marks[i:i+2]
        if p<=x<=q:
            return vals[i]+(vals[i+1]-vals[i])*(x-p)/(q-p)
    raise ArithmeticError(x)

cross=0
arriving=0
for rates,a in product(((Q(13,50),Q(4,13),Q(3,11),Q(7,22)),
                        (Q(31,100),Q(7,24),Q(5,18),Q(13,43))),
                       (3*s/4,s,5*s/4)):
    knots=[Q(i,4)*b for i in range(5)]
    vals=[Q(0)]
    for j,k in enumerate(rates): vals.append(vals[-1]+k*(knots[j+1]-knots[j]))
    t0=interp(vals[-1]-a,vals,knots)
    tau=lambda t:a+interp(t,knots,vals)-vals[-1]
    u=lambda t:t-tau(t)
    v=lambda t:t+tau(t)
    for count in (3,7,17,33,65):
        grid=sorted(set([b*Q(j,count-1) for j in range(count)]+
                        [b-s*j for j in range(1,16)]))
        w=max(y-x for x,y in zip(grid,grid[1:]))
        for old,new in zip(grid,grid[1:]):
            clipped=min(u(new),t0)
            if clipped<=u(old):continue
            for z in range(1,8):
                x=u(old)+(clipped-u(old))*Q(z,8)
                uk=[u(t) for t in knots]
                tstar=interp(x,uk,knots)
                assert old<tstar<=new and tau(tstar)<0 and v(tstar)<x
                assert u(old)<x and tau(old)<0 and x>=v(old) and x<=u(new)
                if t0-x>=2*w:
                    assert v(new)<x and tau(new)<=0
                    arriving+=1
                if x<v(new):
                    assert t0-x<2*w
                cross+=1
# Exact stable overlap verification on selected fine steps near the moving edge.
for gap,a in product((s/8,s/4,s/2,s,2*s,4*s,8*s),(3*s/4,s,5*s/4)):
    for slope in (Q(13,50),Q(4,13)):
        t0=b-a/slope
        tau=lambda t:a+slope*(t-b)
        for k in range(0,200):
            tstar=t0-k*gap/19
            if tstar<0: continue
            new=min(tstar+gap,b)
            x=tstar-tau(tstar)
            if t0-x>=2*gap:
                assert new+tau(new)<x
                arriving+=1
print(f"{cross} exact genuine overlap/crossing checks and {arriving} arriving-cut certificates passed")

R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
assert sum(x*x for c in R for x in c)==21
def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def sc(k,x):
    return tuple(k*a for a in x)
def dot(x,y=None):
    if y is None: y=x
    return sum(a*b for a,b in zip(x,y))
def flat(v):
    return sum(v,())
def out(v):
    return tuple(tuple(sum(R[k][i]*v[k][j] for k in range(6)) for j in range(8))
                 for i in range(3))
def build(k,l,m,n,j,a,b):
    # Marked A=A_<ell⊕A_>ell. Q_ell is graph over the last two axes;
    # J is the actual earlier (possibly skew) U3 projection onto first axis.
    u=(k*a+l*b,m*a+n*b,a,b)
    ju=(u[0]+j*u[1],0,0,0)
    z=(0,)*4+u
    p=add(ju,sc(-1,u))+ju
    d=(zero,zero,zero,zero,z,zero)
    c=(sc(-3,p),add(z,sc(-1,p)),sc(6,p),zero,sc(-2,p),sc(3,z))
    kvec=tuple(add(y,sc(-1,x)) for x,y in zip(d,c))
    return z,p,d,c,kvec

zero=(0,)*8
kernel=0
for k,l,m,n,j,a,b in product((-1,0,1),repeat=7):
    if not(a or b):continue
    z,p,d,c,kv=build(k,l,m,n,j,a,b)
    assert out(d)==out(c)==(z,zero,sc(3,z))
    assert out(kv)==(zero,zero,zero)
    # The physical R_ell readout on 1- and Q_ell terminal B readout on 3+
    # are independent unit coordinate recoveries in the genuine marked blocks.
    assert d[1][-2:]==(0,0) and c[1][-2:]==(a,b)
    assert d[4][-2:]==(a,b) and c[4][-2:]==(0,0)
    cost=dot(flat(kv))
    assert cost==50*dot(p)+11*dot(z)+2*dot(p,z)
    assert cost==50*dot(add(p,sc(Q(1,50),z)))+Q(549,50)*dot(z)
    kernel+=1
print(f"{kernel} exact original switch, split recovery and inherited kernel-norm cases passed")

caps=0
for prime,h in product((2,3,7),range(1,4)):
    mod=prime**h
    hist=[0]*mod
    for a,b in product(range(mod),repeat=2):
        hist[(a+b)%mod]+=1
    assert hist[0]==mod
    assert all(n==mod for n in hist)
    scalar=sum(n for i,n in enumerate(hist) if 3*i%mod==0)
    assert scalar==mod*gcd(3,mod)
    assert len({3*i%mod for i in range(mod)})==mod//gcd(3,mod)
    caps+=1
print(f"{caps} exact full relation / fresh scalar kernel prime-depth controls passed")

tiles=0
for k,l,m,n,j in product((-2,0,2),repeat=5):
    # A two-cell control with full output norm and nontrivial earlier spill.
    data=[build(k,l,m,n,j,1,0),build(k,l,m,n,j,0,1)]
    def detgram(xs):
        a,b=xs
        return dot(a)*dot(b)-dot(a,b)**2
    for order in permutations(range(2)):
        sec=[flat(v[3]) for v in data]
        ds=[detgram(sec)]
        for idx in order:
            sec[idx]=flat(data[idx][2])
            ds.append(detgram(sec))
        assert min(ds)>0
        # Square volume ratio product; both directions are checked exactly.
        lhs=1
        for a,b in zip(ds,ds[1:]): lhs*=Q(max(a,b),min(a,b))
        km=max(isqrt(dot(flat(row[-1])))+1 for row in data)
        # sqrt(21)<5 and all tested physical coordinate lengths are >=1.
        assert lhs<=(1+5*km)**4
        tiles+=1
print(f"{tiles} exact two-cell total absolute squared-volume variation controls passed")
