#!/usr/bin/env python3
"""Exact local p^N-power membership in a totally ramified Eisenstein presentation.
Optional NumPy uses guarded int64 convolution, never floating point.
The cyclotomic driver tests split-parameter moments and bottom cyclotomic moments;
it does not compute a general radical splitting field or exceptional-prime cohomology.
"""
from math import comb, gcd
from fractions import Fraction
from itertools import product
import argparse
try:
    import numpy as np
except ImportError:
    np = None


def vp(a,p):
    if not a: return 10**9
    v=0
    while a%p==0: a//=p;v+=1
    return v


class LocalRing:
    def __init__(self,p,P,N,accelerate=True):
        self.p=p;self.e=e=len(P)-1;self.N=N;self.L=L=e*N+e//(p-1)+1
        self.s=(L+e-1)//e;self.mod=m=p**self.s
        assert P[-1]==1 and P[0]%p==0 and P[0]%(p*p)!=0
        assert all(c%p==0 for c in P[:-1])
        self.P=tuple(c%m for c in P[:-1]); self.one=(1,)+(0,)*(e-1)
        self.fast=bool(accelerate and np is not None and (e+1)*m*m<2**62)
        if self.fast:self.Pnp=np.array(self.P,dtype=np.int64)
        self.pivots={};self.build_count=0
    def constant(self,a):return (a%self.mod,)+(0,)*(self.e-1)
    def pi(self,i=1):
        if i<self.e:return (0,)*i+(1,)+(0,)*(self.e-i-1)
        return self.pow(self.pi(),i) if self.e>1 else self.pow(self.constant(-self.P[0]),i)
    def add(self,a,b):return tuple((x+y)%self.mod for x,y in zip(a,b))
    def sub(self,a,b):return tuple((x-y)%self.mod for x,y in zip(a,b))
    def mul(self,a,b):
        e=self.e;m=self.mod
        if self.fast:
            z=np.convolve(np.array(a,dtype=np.int64),np.array(b,dtype=np.int64))%m
            for i in range(len(z)-1,e-1,-1):
                c=int(z[i]);
                if c:z[i-e:i]=(z[i-e:i]-c*self.Pnp)%m
            return tuple(map(int,z[:e]))
        z=[0]*(2*e-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y:z[i+j]+=x*y
        for i in range(len(z)-1,e-1,-1):
            c=z[i]%m
            if c:
                for j,y in enumerate(self.P):
                    if y:z[i-e+j]-=c*y
        return tuple(x%m for x in z[:e])
    def pow(self,a,n):
        assert n>=0
        z=self.one
        while n:
            if n&1:z=self.mul(z,a)
            n//=2
            if n:a=self.mul(a,a)
        return z
    def val(self,a):
        return min(self.L,min((self.e*vp(x,self.p)+i for i,x in enumerate(a)),default=self.L))
    def depth(self,a):return self.val(self.sub(a,self.one))
    def leading(self,a,i):
        # For a depth-i element, its coefficient relative to pi^i.
        # pi^e/p is a unit with residue -P(0)/p.
        q,r=divmod(i,self.e);x=a[r]//self.p**q
        return x*pow((-self.P[0]//self.p)%self.p,-q,self.p)%self.p
    def inv_principal(self,a):
        assert self.depth(a)>0
        y=self.one
        for _ in range(self.L.bit_length()+1):
            y=self.mul(y,self.sub(self.constant(2),self.mul(a,y)))
        assert self.depth(self.mul(a,y))>=self.L
        return y
    def reduce(self,u,insert=False):
        while True:
            i=self.depth(u)
            if i>=self.L:return True
            lead=self.leading(self.sub(u,self.one),i)
            assert lead
            if i not in self.pivots:
                if not insert:return False
                inv=self.inv_principal(u)
                self.pivots[i]=(u,inv,lead);self.build_count+=1
                u=self.pow(u,self.p)  # close new pivot under pth power
                continue
            _,inv,c=self.pivots[i]
            a=lead*pow(c,-1,self.p)%self.p
            old=i;u=self.mul(u,self.pow(inv,a));assert self.depth(u)>old
    def build(self):
        # If i>e/(p-1), pth power raises depth by e, so these generators vanish at L.
        for i in range(1,self.e//(self.p-1)+1):
            h=self.pow(self.add(self.one,self.pi(i)),self.p**self.N)
            self.reduce(h,True)
    def is_power(self,u):
        assert self.val(u)==0
        return self.reduce(self.pow(u,self.p-1))


def cyclotomic(p,N,accelerate=True):
    n=p**N;m=n//p;e=n-m
    P=[sum(comb(a*m,j) if a*m>=j else 0 for a in range(p)) for j in range(e+1)]
    R=LocalRing(p,P,N,accelerate)
    z=R.add(R.one,R.pi());assert R.val(R.sub(R.pow(z,n),R.one))==R.L
    R.build();return R,z


def weighted_products(R,z,x,k):
    n=R.p**R.N;out=[R.one]*(k+1);zj=R.one
    for a in range(n):
        f=R.sub(R.one,R.mul(zj,x));assert R.val(f)==0
        for j in range(k+1):
            out[j]=R.mul(out[j],R.pow(f,pow(a,j,n)))
        zj=R.mul(zj,z)
    return out


def selected(p,N,k,root):
    """t=root^(p^N), raw moving difference; unit normalizations assumed."""
    assert p>k+2 and k%2==0 and vp(root,p)>0
    R,z=cyclotomic(p,N);n=p**N;d=n*vp(root,p)
    out=[R.one]*(k+1)
    l=1
    while Fraction(l*d,n)<=N+Fraction(1,p-1):
        x=R.constant(pow(root,l,R.mod))
        plus=weighted_products(R,z,x,k);minus=weighted_products(R,z,R.sub(R.constant(0),x),k)
        for j in range(k+1):
            a=comb(k,j)*(2*l)**(k-j)*4**j%n
            out[j]=R.mul(out[j],R.pow(plus[j],a))
            out[j]=R.mul(out[j],R.pow(minus[j],(-a)%n))
        l+=2
    # Top projected Kummer class: actual rational top unit test.
    # Each 1±t^l is p^N-th power over Q_p at d>=n>N+1/(p-1).
    assert d>N+Fraction(1,p-1)
    bits=[R.is_power(v) for v in out]
    return dict(p=p,N=N,k=k,d=d,grade_powers=bits,pivots=R.build_count,fast=R.fast)


def cyclotomic_bottom(p,N,k):
    """Actual level-four cyclotomic class at -1; restriction to mu_(p^N).
    For p>k+2, tame-character descent is injective on its H^1.
    """
    assert p>k+2 and k%2==0
    R,z=cyclotomic(p,N);n=p**N
    u=R.one;zj=R.one
    for a in range(n):
        u=R.mul(u,R.pow(R.add(R.one,zj),pow(4*a,k,n)))
        zj=R.mul(zj,z)
    return dict(p=p,N=N,k=k,divisible=R.is_power(u),pivots=R.build_count,fast=R.fast)


def exhaustive_check(p,N):
    R,z=cyclotomic(p,N,False)
    e=R.e;L=R.L
    assert p**L<=10000
    # pi-adic digits give all residue classes mod pi^L exactly once.
    pis=[R.pi(i) for i in range(L)]
    def key(a):
        # canonical mixed p/π-coordinate mod π^L
        return tuple(x%(p**max(0,(L-i+e-1)//e)) for i,x in enumerate(a))
    units=[]
    for ds in product(range(p),repeat=L-1):
        a=R.one
        for d,b in zip(ds,pis[1:]):
            if d:a=R.add(a,R.mul(R.constant(d),b))
        units.append(a)
    assert len(set(map(key,units)))==p**(L-1)
    image={key(R.pow(a,p**N)) for a in units}
    for a in units:assert R.is_power(a)==(key(a) in image)
    print('exhaustive',p,N,L,len(units),len(image))


def main():
    exhaustive_check(2,1);exhaustive_check(2,2);exhaustive_check(3,1)
    # Both Python and guarded integer-convolution paths must agree on small fields.
    for p,N in ((3,2),(5,1)):
        A,z=cyclotomic(p,N,False);B,z2=cyclotomic(p,N,True)
        for i in range(1,A.L):
            for m in (1,2):
                u=A.add(A.one,A.pi(i));v=B.add(B.one,B.pi(i))
                assert A.pow(u,m)==B.pow(v,m)
                assert A.is_power(u)==B.is_power(v)
        assert not A.is_power(z)  # primitive root of unity has no p^N-th root here
    for p,N,k,root in ((5,2,2,5),(7,2,4,7),(5,3,2,5)):
        a=selected(p,N,k,root);assert all(a['grade_powers']);print(a)
    for p,N,k in ((5,2,2),(7,2,4),(17,1,8),(17,2,8)):
        a=cyclotomic_bottom(p,N,k);print(a)

if __name__=='__main__':main()
