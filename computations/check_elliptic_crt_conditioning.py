#!/usr/bin/env python3
"""Exact arithmetic controls for shared-prime evaluation conditioning.

Independent of the source's modular Smith implementation: computes rational
matrix inverses and exact local transition valuations.
"""
from fractions import Fraction
from itertools import product
from math import factorial, prod
from random import Random

def simplex(n, degree):
    return sorted(x for x in product(range(degree+1), repeat=n) if sum(x)<=degree)

def vals(x,p):
    x=abs(x)
    if x==0:
        return float("inf")
    e=0
    while x%p==0:
        e+=1
        x//=p
    return e

def qval(x,p):
    return vals(x.numerator,p)-vals(x.denominator,p)

def evals(grid,ind):
    return [[prod(x**i for x,i in zip(row,alpha)) for alpha in ind] for row in grid]

def inv(A):
    n=len(A)
    a=[[Fraction(v) for v in row] + [Fraction(int(i==j)) for j in range(n)]
       for i,row in enumerate(A)]
    for j in range(n):
        i=next((i for i in range(j,n) if a[i][j]),None)
        if i is None:
            return None
        a[i],a[j]=a[j],a[i]
        d=a[j][j]
        a[j]=[v/d for v in a[j]]
        for i,row in enumerate(a):
            if i!=j and (f:=row[j]):
                a[i]=[v-f*w for v,w in zip(row,a[j])]
    return [row[n:] for row in a]

def max_inv_valuation(Ainv,p):
    return max(-qval(x,p) for row in Ainv for x in row)

def det_bareiss(A):
    A=[row[:] for row in A]
    n=len(A)
    prev=sign=1
    for j in range(n-1):
        i=next((i for i in range(j,n) if A[i][j]),None)
        if i is None:
            return 0
        if i!=j:
            A[i],A[j]=A[j],A[i]
            sign=-sign
        d=A[j][j]
        for r in range(j+1,n):
            for c in range(j+1,n):
                num=A[r][c]*d-A[r][j]*A[j][c]
                assert num%prev==0
                A[r][c]=num//prev
            A[r][j]=0
        prev=d
    return sign*A[-1][-1]

def bit(n,p):
    return int(pow(n%p,(p-1)//2,p)==p-1)

def odd_node(n,p):
    sq=[a for a in range(1,p) if not bit(a,p)]
    ns=[a for a in range(1,p) if bit(a,p)]
    q,r=divmod(n,p-1)
    return p*q+(sq if r%2==0 else ns)[r//2]

def g(n,p):
    m=n//(p-1)
    return vals(factorial(p*m),p)

def crt(res,mods):
    m=prod(mods)
    out=sum(a*(m//v)*pow(m//v,-1,v) for a,v in zip(res,mods))%m
    return out-m if 2*out>m else out

def sign2(chi,p):
    x=(chi-1)//2
    return (x*(x+1)//2)%2 if p==2 else x%2

def inv_congruence(E,F,p):
    # E is the exact row perturbation; F is the original rational inverse.
    # Criterion E*F in p Mat checks basis stability directly.
    for r,row in enumerate(E):
        for c in range(len(E)):
            assert qval(sum((x*F[i][c] for i,x in enumerate(row) if x),Fraction(0)),p)>=1

def possibly_coupled_seeds(d,D,primes):
    ind=simplex(3,D)
    if d==2:
        assert D==2
        grid=[(1+2*x,a,2*b+x*(x+1)//2) for x,a,b in simplex(3,4) if x+2*a+2*b<=4]
        rng=Random(777)
        while True:
            two=rng.sample(grid,len(ind))
            det=det_bareiss(evals(two,ind))
            if det and vals(det,2)==9:
                break
        return ind,{2:two,**{p:[(odd_node(x,p),a,b) for x,a,b in ind] for p in primes if p!=2}}

    support=[p for p in primes if p!=2 and d%p==0]
    exceptional=int(len(support)%2==0)
    two=[]
    odd={p:[] for p in primes if p!=2}
    for b,a,x in ind:
        chi2=1+2*x
        total=0
        for p,grid in odd.items():
            s=int(exceptional and p==support[0])
            al=(b,a,x)
            chi=odd_node(al[s],p)
            grid.append((chi,*(v for j,v in enumerate(al) if j!=s)))
            if p in support:
                total+=bit(chi,p)+(p%4==3)*sign2(chi2,-1)
        b2=b+exceptional*a+(d%2==0)*sign2(chi2,2)+sum(p%4==3 for p in support)*sign2(chi2,-1)
        assert b2%2==((d%2==0)*sign2(chi2,2)+total)%2
        two.append((chi2,a,b2))
    return ind,{2:two,**odd}

def exercise(d,D,primes):
    ind,G=possibly_coupled_seeds(d,D,primes)
    old={p:evals(G[p],ind) for p in primes}
    inverses={p:inv(old[p]) for p in primes}
    ep={p:max_inv_valuation(inverses[p],p) for p in primes}
    assert all(ep[p]==g(D,p) for p in primes if p!=2)
    assert ep[2]==(4 if d==2 else D+vals(factorial(D),2))
    exps={p:max(3 if p==2 else 1,ep[p]+1) for p in primes}
    mods=[p**exps[p] for p in primes]
    m=prod(mods)
    central=[tuple(crt([G[p][j][i] for p in primes],mods) for i in range(3)) for j in range(len(ind))]
    total=0
    B_D=2**(4*(D//2)+D%2+vals(factorial(D//2),2))*(factorial(3*D//2)//2**vals(factorial(3*D//2),2))
    for cc in (0,1,3):
        lift=[tuple(u+cc*m*((j+i)%3-1) for i,u in enumerate(row)) for j,row in enumerate(central)]
        for chi,a,b in lift:
            assert all(chi%p for p in primes)
            expected=(d%2==0)*sign2(chi,2)
            expected+=sum(bit(chi,p)+(p%4==3)*sign2(chi,-1) for p in primes if p!=2 and d%p==0)
            assert b%2==expected%2
        A=evals(lift,ind)
        F=inv(A)
        for p in primes:
            E=[[x-y for x,y in zip(v,w)] for v,w in zip(A,old[p])]
            inv_congruence(E,inverses[p],p)
            assert max_inv_valuation(F,p)==ep[p]
            assert vals(B_D,p)>=ep[p]
            total+=1
        if d==2:
            # Nonprimitive aliases w=(chi,2a,12b); redundant w3=6a+12b
            # and constant-zero coordinate removed by integral column change.
            Z=inv(evals([(chi,2*a,12*b) for chi,a,b in lift],ind))
            for p in primes:
                assert max_inv_valuation(Z,p)<=vals(B_D*12**D,p)
    assert any((central[i][0]-G[2][i][0])%(2**(exps[2]+18))
               for i in range(len(ind)))
    return total


def smith_orders(A, p, exponent):
    """Local elimination after a globally minimal-valuation pivot."""
    modulus=p**exponent
    a=[[v%modulus for v in row] for row in A]
    out=[]
    size=len(a)
    for i in range(size):
        e,r,c=min((vals(a[j][k],p),j,k) for j in range(i,size) for k in range(i,size))
        assert e<exponent
        a[i],a[r]=a[r],a[i]
        for row in a:
            row[i],row[c]=row[c],row[i]
        u=pow(a[i][i]//p**e,-1,modulus)
        for j in range(i+1,size):
            t=(a[j][i]//p**e)*u%modulus
            for k in range(i,size):
                a[j][k]=(a[j][k]-t*a[i][k])%modulus
            assert not a[j][i]
        out.append(e)
    return out

def root_with_sign(b,z,s,e):
    target=1+8*b+16*z
    roots=[1]
    modulus=2
    for _ in range(1,e):
        roots=[u for r in roots for u in (r,r+modulus)
               if (u*u-target)%(2*modulus)==0]
        modulus*=2
    chi=next(u for u in roots if ((u-1)//2)%2==s)
    assert (chi*chi-1)//8%2==b%2
    assert ((chi*chi-1-8*b)//16-z)%2**(e-4)==0
    return chi

def twisted_checks():
    count=0
    for extra,maxd in [ ((),10), ((0,),6), ((1,),6), ((0,1),4) ]:
        for D in range(maxd+1):
            ind=simplex(2+len(extra),D)
            points=[]
            expected=[]
            for i,n,*alpha in ind:
                m,s=divmod(i,2)
                chi=root_with_sign(n,m,s,68)
                points.append((chi,n,*(2**e*w for e,w in zip(extra,alpha))))
                expected.append(s+4*m+vals(factorial(m),2)+vals(factorial(n),2)
                                +sum(e*w+vals(factorial(w),2)
                                     for e,w in zip(extra,alpha)))
            got=smith_orders(evals(points,ind),2,64)
            assert got==sorted(expected)
            assert got[-1]==4*(D//2)+D%2+vals(factorial(D//2),2)
            for row in points:
                assert ((row[0]*row[0]-1)//8-row[1])%2==0
            count+=1
    return count

if __name__=="__main__":
    primes=(2,3,5,7,11,13)
    n=sum(exercise(d,D,primes) for d,D in [(2,2)]+list(product((3,6,30,210),range(1,4))))
    for p in [3,5,7,11,13,17,19]:
        for D in range(21):
            assert max(g(k,p)+vals(factorial(D-k),p) for k in range(D+1))==g(D,p)
    print(f"{n} exact local basis-transition/inverse checks, including dyadic quadratic core and nonunit monomial scales; 147 independent odd-max checks; {twisted_checks()} all-degree dyadic profile comparisons")
