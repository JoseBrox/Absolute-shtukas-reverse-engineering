"""Exact algebraic checks for AP30–32 (not period-ring or motivic tests)."""
from fractions import Fraction as F
from math import gcd, factorial
import sympy as S


def vp(a, p):
    a = F(a)
    if not a:
        return float('inf')
    n, d = abs(a.numerator), a.denominator
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def sigma(n, k):
    return sum(d**k for d in range(1, n+1) if n % d == 0)


def main():
    counts = dict(polynomials=0, tate=0, bernoulli=0, primitive=0,
                  frobenius=0, depth=0, joint=0, dyadic=0)
    z, w, b2, b4, b6 = S.symbols('z w b2 b4 b6')
    P = 4*z**3+b2*z**2+2*b4*z+b6
    f = z
    for m in range(1, 6):
        f = S.expand(P*S.diff(f,z,2)+S.diff(P,z)*S.diff(f,z)/2)
        q = S.div(f-f.subs(z,w),z-w,z)[0]
        assert S.expand(q*(z-w)-f+f.subs(z,w)) == 0
        assert S.Poly(q,z,w).total_degree() <= m
        assert all(c.q == 1 for c in S.Poly(q,z,w,b2,b4,b6).coeffs())
        counts['polynomials'] += 1
    for k in (0,2,4,6,8,10,12,16):
        for n in range(1,101):
            c = sum(2*d**(k+1)*(1-(-1)**d) for d in range(1,n+1)
                    if n%d==0 and (n//d)%2)
            # Moving roots: even-n terms cancel because d must be odd.
            assert c == (4*sigma(n,k+1) if n%2 else 0)
            counts['tate'] += 1
        if k:
            b = -F(4**k)*F(S.bernoulli(k+2))/(2*factorial(k)*(k+2))
            assert b*(-F(2)**(1-k)*(k+2)/F(S.bernoulli(k+2))) == F(2**k,factorial(k))
            counts['bernoulli'] += 1
        for p in (2,3,5,7,11,13,17,19):
            for d in (1,2,5,10):
                t = p**d
                s = sum(sigma(n,k+1)*t**n for n in range(1,40,2))
                assert vp(s,p)==d
                counts['depth'] += 1
            B=max(0,*((k+1)*j-(p**j-1) for j in range(1,25))) if p!=2 else 0
            for n in range(1,81):
                c = sigma(n,k+1) if n%2 else 0
                C = 1
                prev = F(0)
                for j in range(k+1):
                    if j:
                        C *= -2*(k-j+1)
                    a = F(C*c,n**(j+1))
                    assert n*a+(2*(k-j+1)*prev if j else 0)==(c if j==0 else 0)
                    if c:
                        assert vp(a,p)+n-1>=-B
                    cp = sigma(n//p,k+1) if n%p==0 and (n//p)%2 else 0
                    delta = F(C*(c-cp),n**(j+1))
                    if p!=2:
                        assert vp(delta,p)>=0
                    else:
                        assert vp(delta,p)+n-1>=0
                    counts['primitive'] += 1
                    counts['frobenius'] += 1
                    prev = a
    x = S.symbols('x')
    P = z*(z-1)*(z-x)
    f = z
    qvals = []
    for _ in range(2):
        f = S.expand(P*S.diff(f,z,2)+S.diff(P,z)*S.diff(f,z)/2)
        qvals.append(S.cancel((f.subs(z,x)-f.subs(z,0))/x))
    assert S.expand(qvals[0]-(x-2)/2)==0
    assert S.expand(qvals[1]-(x*x-x+1))==0
    for a0 in range(1,31):
        for b0 in range(a0,31):
            if gcd(a0,b0)!=1: continue
            c=a0+b0; x=F(a0,c)
            ss=(x-2,(x-2)*x,x*x-x+1)
            assert ss[2]-ss[0]-ss[1]==3
            primes=set(S.factorint(6*a0*b0*c*(2*c-a0)*(a0*a0-a0*c+c*c)))
            for p in primes:
                stable = F(vp(c,p)) + (F(max(0,8-2*vp(a0*b0*c,2)),6) if p==2 else 0)
                # Values in L^4, relative to the stable lattice of the square differential.
                vals=[vp(u,p)+2*stable for u in ss]
                assert min(vals)>=0
                assert min(vals)<= (3 if p==2 else (1 if p==3 else 0))
                counts['joint']+=1
    for d in range(1,101):
        stable=max(0,2*d-8)
        for den in (False,True):
            original=4+2*d if not den else 4-4*d+12*((d+1)//2)
            assert 0<=original-stable<=18
            counts['dyadic']+=1
    print(counts, 'total', sum(counts.values()))


if __name__=='__main__':
    main()
