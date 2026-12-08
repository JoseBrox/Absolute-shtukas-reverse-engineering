#!/usr/bin/env python3
"""CP-C05: exact checks of residue/moment and saturation identities.
No p-adic cohomology or comparison theorem is verified by this script.
"""
from fractions import Fraction as Q
from math import comb, factorial, gcd
import sympy as sp

counts = dict(bernoulli=0, moments=0, dyadic_moments=0, depth=0,
              primitive_columns=0, tate_coordinates=0, monodromy=0)


def vp(a, p):
    a = Q(a)
    assert a
    def v(n):
        n = abs(n); d = 0
        while n % p == 0:
            n //= p; d += 1
        return d
    return v(a.numerator) - v(a.denominator)


# Bernoulli residue matrices in the level-4 convention of Kings.
for k in range(2, 42, 2):
    n = k + 2
    b0, bh = sp.bernoulli(n), sp.bernoulli(n, sp.Rational(1, 2))
    r = sp.Rational(2)**(1-n)-1
    assert b0 and bh == r*b0
    C = -sp.Integer(4)**k*b0/(2*factorial(k)*n)
    A = C*((1-r)*sp.eye(3)+r*sp.ones(3))
    inv = ((sp.eye(3)/(1-r))-r*sp.ones(3)/((1-r)*(1+2*r)))/C
    assert A*inv == sp.eye(3)
    assert A.det() == C**3*(1-r)**2*(1+2*r)
    counts['bernoulli'] += 1

# Exact projected finite-level theta moments (TSym convention).
B2 = lambda x: x*x-x+Q(1, 6)
for ell in (2, 3, 5, 7, 11):
    smoothing = 13 if ell == 5 else 5
    for level in (1, 2, 3):
        M = ell**level
        for a0 in (0, 2):
            for k in (2, 4, 6, 8):
                total = 0
                for a in range(a0, 4*M, 4):
                    frac = Q(a, 4*M)
                    # Sum over the M torsion points with this exponent a.
                    ordsum = 2*M*(smoothing**2*B2(frac)-B2((smoothing*frac) % 1))
                    assert ordsum.denominator == 1
                    total += a**k * ordsum.numerator
                expected = Q(4**(k+1), k+2)*(smoothing**2-Q(1,smoothing**k))*Q(sp.bernoulli(k+2,sp.Rational(a0,4)))
                assert gcd(expected.denominator, M) == 1
                assert (total-expected.numerator*pow(expected.denominator,-1,M)) % M == 0
                counts['moments'] += 1
                # Every zero-q-exponent anomaly is supported at a=0;
                # the positive moment annihilates it before taking limits.
                for a in range(a0, 4*M, 4):
                    assert (a == 0) == ((smoothing*a) % (4*M) == 0)
                    if a == 0:
                        assert a**k == 0
                        counts['dyadic_moments'] += 1

# Active cusp depths: stable Tate length, including potential good at 2.
for a in range(1, 36):
    for b in range(1, 36):
        if gcd(a,b)!=1: continue
        c=a+b; x=Q(a,c)
        j=256*(1-x+x*x)**3/(x*x*(1-x)**2)
        for p in sp.factorint(a*b*c):
            p=int(p); depth=vp(a*b*c,p)
            dp=max(0,depth-(4 if p==2 else 0))
            assert max(0,-vp(j,p))==2*dp
            counts['depth']+=1

# Tate X coordinates at 2-torsion: the two moving roots are closest.
# Truncation includes every term needed for these leading valuations.
def X(u, q, n=5):
    T=lambda z: z/(1-z)**2
    return T(u)+sum(T(q**i*u)+T(q**i/u)-2*T(q**i) for i in range(1,n+1))
for p in (2,3,5,7,11):
    for d in range(1,7):
        r=Q(p**d); q=r*r
        X0,X1,X2 = X(Q(-1),q),X(r,q),X(-r,q)
        v2=1 if p==2 else 0
        assert vp(X0,p)==-2*v2
        assert vp(X1-X2,p)==d+2*v2
        assert vp(X1-X0,p)==vp(X2-X0,p)==-2*v2
        assert vp((X2-X1)/(X1-X0),p)==d+4*v2
        counts['tate_coordinates']+=1

# AP17 columns after independently removing their primitive contents.
e,w,v,T=sp.symbols('e w v T')
for m in range(1,9):
    R=(m+1)*(m+2)//2
    E=2*m*R//3-sum(r*(2*m-4*r+1) for r in range(m//2+1))
    A=sum((m-2*r)*(m-2*r+1) for r in range(m//2+1))
    if m>=2: assert 12*(E-A)>=m*R
    basis=[(i,j,m-i-j) for i in range(m+1) for j in range(m-i+1)]
    for p in (3,5,19):
        for d in (1,4):
            k=p**d; cols=[]; upper=0
            for r in range(m//2+1):
                n=m-2*r
                P=sp.Poly((k*w*w-2*e*v)**r*(e+k*w*T+sp.Rational(k,2)*v*T*T)**n,e,w,v,T)
                for j in range(2*n+1):
                    col=[P.coeff_monomial(e**i*w**j0*v**k0*T**j) for i,j0,k0 in basis]
                    content=min(vp(z,p) for z in col if z)
                    q=(j+1)//2; b=j//2; a=j%2
                    coeff=Q((-2)**r * factorial(n),factorial(n-q)*factorial(a)*factorial(b))*Q(k**q,2**b)
                    assert P.coeff_monomial(e**(m-2*r-q+r)*w**a*v**(r+b)*T**j)==coeff
                    assert q*d<=content<=vp(coeff,p)
                    upper+=content
                    cols.append(col)
            det=sp.Matrix(cols).T.det()
            assert det
            residual=vp(det,p)-upper
            digits=0; z=m
            while z>=p: z//=p; digits+=1
            assert residual >= (E-A)*d-2*R*digits
            if p>2*m: assert residual==(E-A)*d
            counts['primitive_columns']+=1

# Actual (phi,N) monodromy chain in a Tate eigenbasis; normalized depth cancels.
for p in (2,3,5,7,11,19):
    for k in range(2,16,2):
        for d in (1,3,12):
            N=sp.zeros(k+2); N[1,0]=d
            for j in range(k): N[j+2,j+1]=2*d*(k-j)
            phi=sp.diag(*[sp.Rational(p)**(-i) for i in range(k+2)])
            assert N*phi==p*phi*N
            e0=sp.eye(k+2)[:,0]
            B=sp.Matrix.hstack(*[(N/d)**j*e0 for j in range(k+2)])
            C=[1]+[2**(j-1)*factorial(k)//factorial(k-j+1) for j in range(1,k+2)]
            assert B==sp.diag(*C)
            assert B.det()==sp.prod(C)
            assert all((2**k*factorial(k)) % c==0 for c in C)
            counts['monodromy']+=1
print(counts)
print('total',sum(counts.values()))
