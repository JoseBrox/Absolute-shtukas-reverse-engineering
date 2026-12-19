#!/usr/bin/env python3
"""Exact finite monic Frobenius-gate fixtures for Z[zeta_15,U]/(U^7-6)."""

from functools import lru_cache
from itertools import product
from math import comb, gcd

PHI15=(1,-1,0,1,-1,1,0,-1,1)


class Monic:
    def __init__(self,n):
        self.n=n
        self.one={(0,0):1}
        self.z={(1,0):1}
        self.u={(0,1):1}

    def num(self,c):
        return {(0,0):c%self.n} if c%self.n else {}

    def add(self,a,b):
        return {k:(a.get(k,0)+b.get(k,0))%self.n for k in a.keys()|b.keys()
                if (a.get(k,0)+b.get(k,0))%self.n}

    def sc(self,c,a):
        return {k:c*v%self.n for k,v in a.items() if c*v%self.n}

    def sub(self,a,b):
        return self.add(a,self.sc(-1,b))

    @lru_cache(maxsize=None)
    def monomial(self,i,j):
        if j>=7:
            return self.sc(6,self.monomial(i,j-7))
        if i>=8:
            ans={}
            for k,c in enumerate(PHI15[:-1]):
                ans=self.add(ans,self.sc(-c,self.monomial(i-8+k,j)))
            return ans
        return {(i,j):1}

    def mul(self,a,b):
        ans={}
        for (i,j),x in a.items():
            for (k,l),y in b.items():
                ans=self.add(ans,self.sc(x*y,self.monomial(i+k,j+l)))
        return ans

    def power(self,a,k):
        out=self.one
        while k:
            if k&1: out=self.mul(out,a)
            a=self.mul(a,a)
            k//=2
        return out

    def f(self,coeffs,x):
        out={}
        for c in reversed(coeffs): out=self.add(self.num(c),self.mul(out,x))
        return out

    def cast(self,a):
        return self.sc(1,a)


def fib_poly(p):
    return [comb(p,j) for j in range(1,p+1)]


F7=(-6,0,0,0,0,0,0,1)


def exceptional_test(p):
    r=Monic(p*p)
    if p in (2,3):
        work=[(r.u,F7,-6)]
        if p==3: work+=[(r.sub(r.power(r.z,5),r.one),fib_poly(3),3)]
    elif p==5:
        work=[(r.sub(r.power(r.z,3),r.one),fib_poly(5),5)]
    else:
        g=[comb(7,j)*(-1)**(7-j) for j in range(8)]
        g[0]-=6
        work=[(r.add(r.u,r.one),g,-7)]
    for x,f,expected in work:
        assert r.f(f,x)=={}
        a=r.power(x,p)
        assert r.f(f,a)==r.num(expected)
        assert r.sc(p,r.f([i*c for i,c in enumerate(f) if i],a))=={}
        # Independently perturb each actual monic coefficient direction modulo p^2.
        assert all(r.f(f,r.add(a,r.sc(p,r.monomial(i,j))))==r.num(expected)
                   for i,j in product(range(8),range(7)))


def eta(p,h):
    n=p**h
    a=1; m=p
    target=pow(6,1-p,n)
    for _ in range(1,h):
        roots=[a+j*m for j in range(p) if pow(a+j*m,7,p*m)==target%(p*m)]
        assert len(roots)==1
        a=roots[0]; m*=p
    assert a%p==1 and pow(a,7,n)==target
    return a


def weak_map(r,p,h):
    u=r.u
    if p==2: z=r.power(r.z,2)
    elif p==3: z=r.power(r.z,13)
    elif p==5:
        z=r.power(r.z,11); u=r.sc(eta(p,h),r.power(u,p))
    elif p==7: z=r.power(r.z,7)
    else:
        z=r.power(r.z,p); u=r.sc(eta(p,h),r.power(u,p))
    assert not r.f(PHI15,z) and not r.f(F7,u)
    return z,u


def rank(cols,p):
    piv={}
    for c in cols:
        col=[v%p for v in c]
        for j in range(len(col)):
            a=col[j]
            if not a: continue
            if j not in piv:
                piv[j]=[v*pow(a,-1,p)%p for v in col]
                break
            col=[(v-a*w)%p for v,w in zip(col,piv[j])]
    return len(piv)


def automorphism_test(p):
    r=Monic(p)
    z,u=weak_map(r,p,1)
    basis=list(product(range(8),range(7)))
    imgs=[r.mul(r.power(z,i),r.power(u,j)) for i,j in basis]
    assert rank([[x.get(b,0) for b in basis] for x in imgs],p)==56
    zf,uf=r.power(r.z,p),r.power(r.u,p)
    if p not in (2,3,5,7):
        assert (z,u)==(zf,uf)
    else:
        assert (z,u)!=(zf,uf)
        assert not r.power(r.sub(z,zf),p**3) and not r.power(r.sub(u,uf),p**3)
    for h in (2,3,5):
        d=Monic(p**h)
        z,u=weak_map(d,p,h)
        e=Monic(p**(h-1))
        assert (e.cast(z),e.cast(u))==weak_map(e,p,h-1)


def I(k,n):
    return tuple(gcd(n,6**max(0,(k-j+6)//7)) for j in range(7))


def pmul(p,n,ds): return tuple(gcd(n,p*x) for x in ds)


def actual_slot_gates():
    for p,h in product((2,3,5,7),range(1,6)):
        n=p**h
        j4,j5=(11,12) if p==2 else (8,10) if p==3 else (4,5)
        for k in (4,5,7,j4,j5):
            support=I(k,n)
            gate=pmul(p,n,support)
            cut=pmul(p,n,gate)
            if p in (2,3):
                assert gate==I(k+7,n) and cut==I(k+14,n)
                assert (gate==(n,)*7)==(k+7>=7*h)
            else:
                assert support==(1,)*7
                assert (gate==(n,)*7)==(h==1)
        if p in (2,3) and h==2:
            assert [sum(x!=n for x in I(k+7,n)) for k in (4,5,7)]==[3,2,0]
            r=Monic(n)
            # A retained upstairs map fixes U: discrepancy on primitive U^k,
            # after factoring its exact old rail, is the unit (1-U^((p-1)k)).
            for k in (4,5,7):
                x=r.power(r.u,k)
                diff=r.sub(x,r.power(x,p))
                assert diff==r.mul(x,r.sub(r.one,r.power(r.u,(p-1)*k)))


def long_scalar_gate(p,a,b):
    # Scalar coefficient model C=O/p[Y]/Y^b, not slot multiplication on I7/J5.
    r=Monic(p)
    for h in range(2,6):
        n=p**h
        lr=lambda k:7*h-k
        assert sum(next(d for d in range(h+1) if p**d==n//x) for x in I(7+a,n))==lr(7+a)
        assert sum(next(d for d in range(h+1) if p**d==n//x) for x in I(7+b,n))==lr(7+b)
    image=lambda k,d:{p**d*j for j in range(k) if p**d*j<k}
    tail=set(range(a,b))
    assert all(p*j>=b for j in tail)
    if p==2:
        assert [image(b,d)&tail for d in (1,2,3)]==[{4},{4},set()]
        assert (image(b,1),image(a,1))==({0,2,4},{0,2})
    else:
        assert image(b,1)==image(a,1)=={0}
        V=r.sub(r.power(r.z,5),r.one)
        assert V and not r.power(V,2) and not r.power(V,3)


def p3_normalization_fixture():
    r=Monic(3**6)
    V=r.sub(r.power(r.z,5),r.one)
    # W=V/U^3. Clear old U denominators in W^7=-V/8 and in its Eisenstein law.
    assert r.add(r.sc(8,r.power(V,7)),r.mul(V,r.power(r.u,21)))=={}
    assert r.add(r.sub(r.sc(64,r.power(V,14)),r.sc(24,r.mul(r.power(V,7),r.power(r.u,21)))),
                 r.sc(3,r.power(r.u,42)))=={}
    vals=[2*i+7*j for i,j in product(range(7),range(2))]
    assert len({v%14 for v in vals})==14
    gaps=set(range(14))-{v for v in vals if v<14}
    assert gaps=={1,3,5} and sum(v//14 for v in vals)==3
    assert all(any(n>=v and (n-v)%14==0 for v in vals) for n in range(6,45))


if __name__=="__main__":
    for p in (2,3,5,7): exceptional_test(p)
    for p in (2,3,5,7,11,13,17,31): automorphism_test(p)
    actual_slot_gates()
    long_scalar_gate(2,4,5)
    long_scalar_gate(3,1,3)
    p3_normalization_fixture()
    print("All exceptional polynomial defects; full monic retained and good Frobenius maps.")
    print("Actual scalar slot gates at depths 1..5, CP374 typed image tails, and p3 Apéry checks passed.")

