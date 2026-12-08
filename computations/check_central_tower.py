#!/usr/bin/env python3
"""Exact exponent, cyclotomic determinant, and split quantum-matrix tests."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt
import sympy as S

# Monomials in formal symbols z,y, and f_i, with z^n=prod f_i^i,
# y^n=prod f_i. This checks identities independently of special values.
def norm(n,a,b,c):
    za,a=divmod(a,n); yb,b=divmod(b,n)
    return (a,b,tuple(v+za*i+yb for i,v in enumerate(c)))

def mul(n,m,h):
    return norm(n,m[0]+h[0],m[1]+h[1], [x+y for x,y in zip(m[2],h[2])])

def powm(n,m,k):
    return norm(n,k*m[0],k*m[1],[k*v for v in m[2]])

def zimage(n,k):
    d=pow(k,-1,n)
    return norm(n,d,0,[((d*i)%n-d*i)//n for i in range(n)])

def theta(n,k,m):
    d=pow(k,-1,n); c=[0]*n
    for i,v in enumerate(m[2]): c[k*i%n]=v
    return mul(n,norm(n,0,m[1],c),powm(n,zimage(n,k),m[0]))

def sigma(n,k,m):
    c=[0]*n
    for i,v in enumerate(m[2]): c[(i+k)%n]=v
    zs=norm(n,1,-k,[int(i<k) for i in range(n)])
    return mul(n,norm(n,0,m[1],c),powm(n,zs,m[0]))

def lift(n,p,m):
    N=p*n; c=[m[2][i%n] for i in range(N)]
    return norm(N,p*m[0],p*m[1],[v-m[0]*(i//n) for i,v in enumerate(c)])

def check_exponents():
    act=trans=0
    for n in (5,7,11,25,49):
        z=norm(n,1,0,[0]*n); units=[k for k in range(1,n) if gcd(k,n)==1]
        for k in units:
            assert theta(n,k,sigma(n,1,z))==sigma(n,k,theta(n,k,z))
            act+=1
            for l in units:
                assert theta(n,k,theta(n,l,z))==theta(n,k*l%n,z)
                act+=1
    for n,p in ((5,5),(25,5),(7,7),(49,7)):
        N=n*p; z=norm(n,1,0,[0]*n)
        zz=lift(n,p,z)
        assert powm(N,zz,n)==lift(n,p,powm(n,z,n))
        assert sigma(N,1,zz)==lift(n,p,sigma(n,1,z))
        trans+=2
        for k in range(1,N):
            if gcd(k,N)==1:
                assert theta(N,k,zz)==lift(n,p,theta(n,k%n,z))
                trans+=1
    print('cyclotomic automorphism identities:',act,'tower transition identities:',trans)

def check_ghosts():
    T=S.Symbol('T'); count=0; sums=0
    for p,r in ((5,1),(5,2),(5,3),(7,1),(7,2),(11,1)):
        n=p**r; phi=n-n//p; C=S.cyclotomic_poly(n,T)
        for a in range(r+2):
            # Exact resultant = norm of zeta_n^(p^a)-1, including zero.
            f=S.rem(T**(p**a % n)-1,C,T)
            res=abs(int(S.resultant(C,f,T)))
            assert res==(p**(p**a) if a<r else 0)
            count+=1
        for k in range(0,12):
            total=Q(0); ker=0
            for i in range(k+1):
                dim=1 if i==0 else p**i-p**(i-1)
                a=k-i
                if a>=r: ker+=dim
                else: total+=Q(dim,p**(r-a)-p**(r-a-1))
            assert Q(ker,p**k)==(Q(0) if k<r else Q(1,n))
            assert total/p**k==(Q(k,n)+Q(1,phi) if k<r else Q(r,n))
            sums+=1
    print('exact cyclotomic norm resultants:',count,'ghost rank/index checks:',sums)

def prime(P): return P>=2 and all(P%d for d in range(2,isqrt(P)+1))

def check_quantum():
    cases=0
    for n in (5,7,11,25,49):
        P=next(P for P in range(n+1,10000,n) if prime(P))
        zeta=next(z for z in range(2,P) if pow(z,n,P)==1 and all(pow(z,n//l,P)!=1 for l in (5,7,11) if n%l==0))
        for u in (2,3,4,5):
            if u%P in (0,1): continue
            def S_op(v):
                out=[0]*n
                for j,a in enumerate(v):
                    zj=pow(zeta,j,P)
                    out[j]=(out[j]+zj*a)%P
                    out[(j+1)%n]=(out[(j+1)%n]+(1-zj)*a*(u if j==n-1 else 1))%P
                return out
            for j in range(n):
                v=[int(i==j) for i in range(n)]; w=v[:]; acc=[0]*n
                for _ in range(n):
                    acc=[(a+b)%P for a,b in zip(acc,w)]; w=S_op(w)
                assert w==v
                assert acc==[n*(1 if j==0 else u)%P]+[0]*(n-1)
                cases+=1
    print('exact quantum-addition basis/projector checks:',cases)

if __name__=='__main__':
    check_exponents();check_ghosts();check_quantum()
