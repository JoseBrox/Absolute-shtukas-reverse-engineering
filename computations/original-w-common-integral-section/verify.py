#!/usr/bin/env python3
"""Exact finite controls; these integral flags are not physical W score data."""
from math import gcd,lcm
from itertools import product
from random import Random

def lin(cols, yy, p, m):
    # Row and column elimination modulo p^h. Return membership as a function.
    n=len(yy); k=len(cols)
    rows=[[c[i]%m for c in cols]+[int(i==j) for j in range(n)] for i in range(n)]
    divs=[m]*n
    for t in range(min(n,k)):
        g,i,j=min((gcd(m,rows[i][j]),i,j) for i in range(t,n) for j in range(t,k))
        if g==m: break
        rows[t],rows[i]=rows[i],rows[t]
        for r in rows:r[t],r[j]=r[j],r[t]
        rr=rows[t]; u=pow(rr[t]//g,-1,m//g); rr[:]=[(a*u)%m for a in rr]
        assert rr[t]==g
        for i in range(t+1,n):
            r=rows[i]; z=r[t]//g
            assert not r[t]%g
            if z:r[:]=[(a-z*b)%m for a,b in zip(r,rr)]
        # Eliminate remaining pivot-row coefficients by column additions;
        # lower pivot-column entries are zero; earlier pivot rows are diagonal.
        for j in range(t+1,k): assert not rr[j]%g;rr[j]=0
        divs[t]=g
    cond=[(r[k:],g) for r,g in zip(rows,divs) if g>1]
    return lambda v: all(sum(a*b for a,b in zip(c,v))%g==0 for c,g in cond)

def plus(v,w):return tuple(x+y for x,y in zip(v,w))
def mul(d,v):return tuple(d*x for x in v)
def pad(v):return tuple(v)+(0,)*(D-len(v))
def mask(v,a,b):return tuple(x if a<=i<b else 0 for i,x in enumerate(v))
D=12
E=[tuple(int(i==j) for i in range(D)) for j in range(D)]
z=(0,)*D
# Upper triangular common flag. Terminal lower directions mix earlier ones.
rng=Random(8923)
F=[tuple(rng.randrange(-4,5) if i<j else int(i==j) for i in range(D)) for j in range(D)]
def rho(v,d):
    v=list(v)
    for j in reversed(range(d,D)):
        c=v[j];v=[x-c*y for x,y in zip(v,F[j])]
    return tuple(v)
def block(coeff,v):return sum((mul(d,v) for d in coeff),())
marks=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
# Threshold (integer number of flag directions) of a regular or crossed pair.
# Heads (a,b], nearest common H, true T contained in all regular terminals.
a=[0,1,2,2,2,2,2,2,2,2]; b=[3,3,3,3,3,3,3,3,4,5]
f=[7,8,8,8,8,8,8,8,8,9]; e=[12,12,12,12,12,12,12,12,11,11]
def edge(i,j):return (a[i],b[j],6,5,e[j],f[i])
cross=(a[2],b[7],6,5,11,10)
V=[edge(0,0),edge(1,1),cross,edge(8,8),edge(9,9)]
W=[cross,edge(0,1),edge(8,9),edge(9,9)]
def cols(edge):
    a,b,c,d,e,f=edge
    return [block(mark,v) for mark,vs in zip(marks,[E[:a],E[b:],E[:c],E[d:],E[:e],F[f:]]) for v in vs]
def paid(edge):
    a,b,_,_,e,f=edge
    return [mask(v,a,b) for v in F[f:e]]
def q(y):
    u,v,w=y[:D],y[D:2*D],y[2*D:]
    return mask(plus(rho(w,10),plus(mul(2,v),mul(-3,u))),0,5)
def iota(x):return x+mul(2,x)+z
def random_sum(columns):
    v=(0,)*(3*D)
    for col in columns:v=plus(v,mul(rng.randrange(-7,8),col))
    return v
controls=0; full_pass=0; distinct=0
for p,m in [(2,2),(2,8),(3,3),(3,9),(5,5)]:
    distinct_here=0; o=m//gcd(3,m)
    fs={ed:lin(cols(ed),(0,)*(3*D),p,m) for ed in set(V+W)}
    ps={ed:lin(paid(ed),z,p,o) for ed in set(V+W)}
    common=cols((0,5,6,5,11,10))
    for k in range(120):
        x=pad([rng.randrange(-6,7) for _ in range(5)])
        if k%4==0:x=mask(F[10],0,5)
        elif k%4==1:x=mask(F[9],0,5)
        if k%3:y=plus(random_sum(common),iota(mul(3,x)))
        else:y=tuple(rng.randrange(m) for _ in range(3*D))
        qq=q(y); neutral=plus(y,mul(-1,iota(qq)))
        assert q(iota(x))==x and q(neutral)==z
        Ks=[]; outcomes=[]
        for tests in [V,W]:
            good=all(fs[ed](y) for ed in tests)
            K=all(fs[ed](neutral) for ed in tests);Ks.append(K);outcomes.append(good)
            g=gcd(m,3); divisible=all(u%g==0 for u in qq)
            if divisible:
                unit=pow(3//g,-1,o) if o>1 else 0
                paidx=tuple((u//g)*unit%o for u in qq)
                paid_good=all(ps[ed](mask(paidx,ed[0],ed[1])) for ed in tests)
            assert good==(K and divisible and paid_good)
            assert all(fs[ed](iota(mul(3,x))) for ed in tests)==all(ps[ed](mask(x,ed[0],ed[1])) for ed in tests)
            controls+=1;full_pass+=good
        assert Ks[0]==Ks[1]
        distinct_here+=outcomes[0]!=outcomes[1]
    if m==3:assert not distinct_here
    distinct+=distinct_here
assert full_pass and distinct
print('Literal six-column signed admissions:',controls,'whole-output tests;',full_pass,'passed;',distinct,'directionally distinct fixtures.')
# Exhaustive two-dimensional ordinary floors. V=v Z e1, W=<(a,0),(b,c)>.
# The q rather than p power observation floor is in the ambient Z^2.
def length(n,p):
    k=0
    while n%p==0:k+=1;n//=p
    assert n==1;return k
ct=0; terms=[0,0,0]; signs=set(); common_positive=0; joint=0
for p,j in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1)]:
    n=p**j; H={(i,0) for i in range(n)}
    for v,a,b,c in product(range(1,7),range(1,7),range(5),range(1,7)):
        Vj={(v*i%n,0) for i in range(n)}; Sj={(a*i%n,0) for i in range(n)}
        Wj={((a*i+b*k)%n,c*k%n) for i,k in product(range(n),repeat=2)}
        Tj=Wj&Vj; B=Wj&H
        # The source floor in W for projecting to the true line cZ.
        k0=lcm(n//gcd(n,c),gcd(a,n)//gcd(gcd(a,n),b))
        floor=n//k0
        assert {k for k in range(n) if any((a*i+b*k)%n==c*k%n==0 for i in range(n))}==set(range(0,n,k0))
        f=length(floor,p)
        aa=length(len(Tj)//len(Sj&Tj),p)
        true=length(len(Sj)//len(Sj&Vj),p)
        debit=length(len(Wj)//len(Tj),p)
        assert debit-j==true-f-aa
        terms=[n0+int(x>0) for n0,x in zip(terms,(true,f,aa))]
        joint+=min(true,f,aa)>0
        signs.add((debit>j)-(debit<j))
        # C0=lcm(a,v) Z e1 is a genuine common ordinary subgroup.
        Uj={((x+xx)%n,y) for x,y in Wj for xx,_ in Vj}
        c0=length(len(Uj&H)//len(Vj&H),p)
        projected=length(len({y for x,y in Wj}),p)
        assert debit-projected==c0<=length(gcd(lcm(a,v),n),p)
        common_positive+=c0>0
        ct+=1
assert signs=={-1,0,1} and min(terms)>0 and common_positive>0
print('Ordinary saturation and projected common-hull identities:',ct,'fixtures.')
print('Positive true/floor/incidence terms:',*terms,'; all three positive:',joint,'; common-hull debit positive:',common_positive)
# Ambient floors, directly fresh kernels and high-to-low reduction are distinct.
# Coordinates q=i^{-1} on the second factor after an integral unimodular shear.
# z constrained by 6z=0 (no ordinary survivor); x=3a t with marked ordinary a.
# Compare with direct enumeration in the unchanged sheared ambient coordinates.
def shear(z,x,m):return ((z+x)%m,(2*z+3*x)%m)
paths=0; raw_gap=0
for p,h,k,a,b in product((2,3),(1,2),(0,1,2),(1,2,3,6),(1,2,3,6)):
    m=p**h; hi=p**(h+k); jj=m//gcd(m,3)
    def obs(a):return {shear(0,3*a*t,m) for t in range(m)}
    def fresh(a):return {shear(z,3*a*t,m) for z in range(hi) if 6*z%hi==0 for t in range(m)}
    A=obs(a); B0=obs(b); Ahi=fresh(a)
    kcarry=len({z%m for z in range(hi) if 6*z%hi==0})
    pa={(a*t)%jj for t in range(jj)};pb={(b*t)%jj for t in range(jj)}
    assert len(B0)*len(pa&pb)==len(pb)*len(A&B0)
    assert len(Ahi)==len(A)*kcarry
    if m==3:assert A==B0=={(0,0)}
    paths+=1;raw_gap+=len(Ahi)>len(A)
print('Independent sheared ordinary/effective and high-to-low floor controls:',paths,';',raw_gap,'strict fresh gaps.')
for b in range(7):
    blocks=[]
    for s in range(3):
        n=6+2*b;rows=[]
        def row(pairs):
            v=[0]*n
            for i,c in pairs:v[i]=c
            return v
        rows+=[row([(0,1),(1,-1)]),row([(2,1),(3,-1)]),row([(0,1),(2,-1),(4,-1),(5,-1)])]
        rows.extend(row([(i,1),(6+l,-1)]) for l,i in enumerate([0]*b+[2]*b))
        blocks.extend([([0]*(n*s))+r+([0]*(n*(2-s))) for r in rows])
    read=[int(i%(6+2*b)==0) for i in range(18+6*b)];blocks.append(read)
    assert len(blocks)==10+6*b and all(len(r)==18+6*b for r in blocks)
    hd=1
    for r in blocks:hd*=1+sum(x*x for x in r)
    assert hd==4*5**3*3**(6*(b+1))
print('Joint common-image stacked-matrix row, column and Hadamard checks: 7 guard counts.')
print('Scope: exact coefficient and finite-floor controls only; no physical W rank, reverse all-prime sum or real metric computed.')
