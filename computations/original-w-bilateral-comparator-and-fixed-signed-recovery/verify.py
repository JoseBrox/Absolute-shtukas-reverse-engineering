#!/usr/bin/env python3
"""Exact interval, integer equation and carried-floor controls; no native W weights."""
from fractions import Fraction as Q
from itertools import product


def contains(a, b):
    return a[0] <= b[0] <= b[1] <= a[1]


def disjoint(a, b):
    return a[1] <= b[0] or b[1] <= a[0]


ng = 0
for n in range(9, 41):
    for t in range(1, (n+1)//2):
        for theta in (Q(-1,65536), Q(0), Q(1,65536)):
            ts = [Q(i,10*n) for i in range(n+1)]
            l = [Q(-3,2)+z-theta for z in ts]
            u = [Q(3,2)+z+theta for z in ts]
            f = [-1+z/16+theta for z in ts]
            e = [1-z/16-theta for z in ts]
            m, i = t-1, n-t+1
            L, R = (l[0],u[m]), (l[i],u[n])
            SL, SR = (f[0],e[m]), (f[i],e[n])
            BL, BR = (l[0],l[t]), (u[n-t],u[n])
            thin = (Q(-1,1024)+theta,Q(1,1024)-theta)
            assert all(contains((f[j],e[j]),thin) for j in range(n+1))
            assert all(contains(L,(l[j],u[j])) for j in range(t))
            assert all(contains(R,(l[j],u[j])) for j in range(i,n+1))
            assert contains((f[0],e[0]),SL) and contains(SL,(f[m],e[m]))
            assert contains((f[i],e[i]),SR) and contains(SR,(f[n],e[n]))
            assert contains(L,BL) and contains(R,BR)
            assert disjoint(L,BR) and disjoint(R,BL)
            assert contains((f[n],e[n]),SR) == (t == 1)
            assert (L == (l[0],u[0])) == (t == 1)
            assert e[0]-e[m] == f[m]-f[0] == ts[m]/16
            assert e[i]-e[n] == f[n]-f[i] == (ts[n]-ts[i])/16
            ng += 1


def det(u):
    a = [list(r) for r in u]
    den = 1
    for i in range(len(a)-1):
        p = a[i][i]
        assert p != 0
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                z = p*a[j][k]-a[j][i]*a[i][k]
                assert z%den == 0
                a[j][k] = z//den
        for j in range(i+1,len(a)):
            a[j][i] = 0
        den = p
    return a[-1][-1]


def coeff(m,s):
    count=2+4*s+m*(s+1)
    def row(entries):
        x=[0]*count
        for j,a in entries: x[j]=a
        return x
    a=[row([(0,1),(1,-1)])]
    core=[0]
    for i in range(s):
        k=2+4*i
        core.append(k)
        a += [row([(k,1),(k+1,-1)]),
              row([(0,1),(k,-1),(k+2,-1),(k+3,-1)])]
    for i,k in enumerate(core):
        for j in range(m):
            a += [row([(k,1),(2+4*s+i*m+j,-1)])]
    assert len(a)==2*s+1+m*(s+1)
    return [[int(i==j)+sum(b*c for b,c in zip(x,y))
             for j,y in enumerate(a)] for i,x in enumerate(a)]


for m in range(10):
    assert det(coeff(m,1)) == 2**(2*m)*(m+3)*(3*m+13)
    assert det(coeff(m,2)) == 2**(3*m)*(m+3)*(3*m+11)*(3*m+15)


def add(A,B,q):
    return {tuple((x+y)%q for x,y in zip(a,b)) for a,b in product(A,B)}


def ideal(p,j,a):
    q=p**j
    return range(0,q,p**a)


nf = nstrict = nsplit = 0
for p,j,k,a,l,r in product((2,3),(1,2),range(3),range(4),range(4),range(4)):
    q = p**j
    big = p**(j+k)
    Mh = {(z,z,p**a*z%big) for z in range(big)}
    M = {tuple(x%q for x in z) for z in Mh}
    Z = {z for z in M if z[2]==0}

    def raw_high(mode, i):
        old = int(mode>=2)
        b = mode%2
        if old:
            vals = {p**(1+b)*v%big for v in range(big)}
        else:
            vals = {v for v in range(big) if p**(2+b)*v%big==0}
        return {tuple(v if n==i else 0 for n in range(3)) for v in vals}
    ULh, URh = raw_high(l,0),raw_high(r,1)
    UL, UR = [{tuple(x%q for x in z) for z in U} for U in (ULh,URh)]
    OL = {(x,0,0) for x in ideal(p,j,1+l%2)} if l>=2 else {(0,0,0)}
    OR = {(0,x,0) for x in ideal(p,j,1+r%2)} if r>=2 else {(0,0,0)}
    U, O = add(UL,UR,q), add(OL,OR,q)
    assert O<=U
    raw, ordinary = add(M,U,q),add(M,O,q)
    if big<=9:
        directly = add(Mh, add(ULh, URh, big), big)
        assert raw == {tuple(x%q for x in v) for v in directly}
    credit = add(U&Z,O,q)
    assert len(raw)*len(credit)==len(ordinary)*len(U)
    assert len(raw)%len(ordinary)==0
    assert U&add(M,O,q)==credit
    assert len(raw)*len(Z)<=q*q*len(ordinary)
    nf += 1
    nstrict += int(not Z <= U)
    nsplit += int(len(Z) < len({x for x,y,z in Z})*len({y for x,y,z in Z}))
assert nstrict>0 and nsplit>0

print(f'Actual chord endpoint arithmetic: {ng} cases; asymmetric right inclusion verified.')
print('Fixed signed equation constants: 20 exact determinants.')
print(f'Independent carried-floor controls: {nf}; neutral not wholly available in {nstrict}; neutral nonsplit in {nsplit}.')
print('No native signed stock weight or ordinary/fresh equality assumed.')
