"""Independent exact checks of CP-C05 arithmetic inputs and the gcd bound.
These do not verify motivic classes or any Hodge comparison theorem.
"""
from fractions import Fraction as Q
from math import gcd, factorial
from functools import reduce
import sympy as sp

B2=lambda x:x*x-x+Q(1,6)
counts=dict(matrix=0,moment=0,zero_exponent=0,depth=0,gcd_budget=0,monodromy=0)
for k in range(2,42,2):
    n=k+2
    B=Q(sp.bernoulli(n)); H=Q(sp.bernoulli(n,sp.Rational(1,2)))
    r=Q(1,2**(k+1))-1
    assert H==r*B
    b=-Q(4**k,2*factorial(k)*(k+2))*B
    A=sp.Matrix(3,3,lambda i,j:sp.Rational(b if i==j else b*r))
    assert A.det()==sp.Rational(b**3*(1-r)**2*(1+2*r))!=0
    counts['matrix']+=1
for ell in (2,3,5,7,11):
    C=13 if ell==5 else 5
    for level in (1,2,3):
        M=ell**level
        for a0 in (0,2):
            for k in (2,4,6,8):
                terms=[]
                for a in range(a0,4*M,4):
                    z=Q(a,4*M)
                    u=2*M*(C*C*B2(z)-B2((C*z)%1))
                    assert u.denominator==1
                    terms.append(a**k*u)
                    assert (a==0)==(C*a%(4*M)==0)
                    if a==0:
                        assert a**k*u==0
                        counts['zero_exponent']+=1
                res=Q(4**(k+1),k+2)*(C*C-Q(1,C**k))*Q(sp.bernoulli(k+2,sp.Rational(a0,4)))
                assert gcd(res.denominator,M)==1
                assert (sum(terms)-res.numerator*pow(res.denominator,-1,M))%M==0
                counts['moment']+=1
for a in range(1,36):
    for b in range(1,36):
        if gcd(a,b)!=1:continue
        c=a+b;x=Q(a,c)
        J=256*(1-x+x*x)**3/(x*x*(1-x)**2)
        def val(q,p):
            def v(n):
                d=0
                while n%p==0:n//=p;d+=1
                return d
            return v(q.numerator)-v(q.denominator)
        for p,e in sp.factorint(a*b*c).items():
            d=max(0,e-4*(p==2))
            assert max(0,-val(J,int(p)))==2*d
            counts['depth']+=1
        for n in (a,b,c):
            ds=[max(0,e-4*(p==2)) for p,e in sp.factorint(n).items()]
            ds=[d for d in ds if d]
            if ds:
                g=reduce(gcd,ds)
                assert all(d%g==0 for d in ds)
                assert 2**g<=n
                counts['gcd_budget']+=1
for p in (2,3,5,7,11,19):
    for k in range(2,16,2):
        for d in (1,3,12):
            N=sp.zeros(k+2);N[1,0]=d
            for j in range(k):N[j+2,j+1]=2*d*(k-j)
            phi=sp.diag(*[sp.Rational(p)**(-i) for i in range(k+2)])
            assert N*phi==p*phi*N
            e=sp.eye(k+2)[:,0]
            v=e
            cs=[1]
            for j in range(1,k+2):
                v=(N/d)*v
                C=2**(j-1)*factorial(k)//factorial(k-j+1)
                assert v==C*sp.eye(k+2)[:,j]
                cs.append(C)
            assert all((2**k*factorial(k))%a==0 for a in cs)
            counts['monodromy']+=1
print(counts)
