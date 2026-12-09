"""Exact arithmetic checks for RA136--139; no number-field or period realization.

Uses the original E_(96/215) over explicit quadratic finite fields. Checks
actual torsion incidences, the CRT identities in quadratic rings mod r^2,
GT39's homogeneous gcd/size, and the raw moving-plane annihilator.
"""
from fractions import Fraction
from math import gcd, prod


def prime_factors(n):
    out = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def nonsquare(p):
    return next(d for d in range(2, p) if pow(d, (p-1)//2, p) == p-1)


def field_test(p, s=5, M=3):
    d = nonsquare(p)
    z, o = (0, 0), (1, 0)
    def add(x, y): return ((x[0]+y[0]) % p, (x[1]+y[1]) % p)
    def neg(x): return ((-x[0]) % p, (-x[1]) % p)
    def sub(x, y): return add(x, neg(y))
    def mul(x, y):
        a, b = x; c, e = y
        return ((a*c+d*b*e) % p, (a*e+b*c) % p)
    def inv(x):
        a, b = x
        t = pow((a*a-d*b*b) % p, -1, p)
        return (a*t % p, -b*t % p)
    def div(x, y): return mul(x, inv(y))
    lam = (96*pow(215, -1, p) % p, 0)
    A = neg(add(o, lam)); C = lam
    roots = [z, o, lam]
    tags = [(x, z) for x in roots]
    def plus(P, Q):
        if P is None: return Q
        if Q is None: return P
        x, y = P; X, Y = Q
        if x == X:
            if add(y, Y) == z: return None
            slope = div(add(add(mul((3, 0), mul(x, x)), mul((2, 0), mul(A, x))), C), mul((2, 0), y))
        else:
            slope = div(sub(Y, y), sub(X, x))
        x3 = sub(sub(sub(mul(slope, slope), A), x), X)
        return x3, sub(mul(slope, sub(x, x3)), y)
    def times(n, P):
        Q = None
        while n:
            if n & 1: Q = plus(Q, P)
            n >>= 1
            if n: P = plus(P, P)
        return Q
    squares = {}
    elems = [(a, b) for a in range(p) for b in range(p)]
    for t in elems: squares[mul(t,t)] = t
    found = set(); nonsplit = set(); nchecks = 0
    for x in elems:
        if x not in squares or x in roots: continue
        y = squares.get(mul(mul(x, sub(x, o)), sub(x, lam)))
        if y is None: continue
        P = (x, y)
        for m in range(1, M+1):
            N = 2*s*m
            if times(N, P) is not None or any(times(N//q, P) is None for q in prime_factors(N)): continue
            i = tags.index(times(s*m, P))
            found.add((i,m))
            if x[1] or squares[x][1] or y[1]: nonsplit.add((i,m))
            for j,T in enumerate(tags):
                for n in range(1,M+1):
                    R = plus(T,times(n,P))
                    order = s*s*int(R is None)-int(times(s,R) is None)
                    want = int(i==j)*(s*s*int(n%(2*s*m)==s*m)-int(n%(2*m)==m))
                    assert order == want, (p,i,m,j,n,order,want)
                    nchecks += 1
    return found, nonsplit, nchecks


def crt_check():
    stamps = [11,13,19,23,29,31,37,41,47]
    R = prod(r*r for r in stamps)
    q, N, H = 53, 121, 215*8
    D = q**N
    # t_i and B0 have arbitrary integral quadratic-ring coordinates after clearing H.
    B0 = (Fraction(1)+Fraction(1,H), Fraction(0))
    t = [(Fraction(i+3), Fraction(2*i+1)) for i in range(len(stamps))]
    A = [(D*pow(H,-1,r*r)*pow(R//(r*r),-1,r*r)*(R//(r*r))) % R for r in stamps]
    Z = tuple(sum(A[i]*H*(t[i][j]+(stamps[i] if j==0 else 0)-B0[j]) for i in range(len(stamps))) for j in range(2))
    assert all(v.denominator==1 for v in Z)
    # Choose a rational correction divisible by R so the numerator is a unit
    # at all places over q (norm test in Q(sqrt(2))).
    j = next(j for j in range(3) if ((Z[0]+j*R)**2-2*Z[1]**2)%q)
    Z = (Z[0]+j*R,Z[1])
    B = tuple(B0[j]+Z[j]/D for j in range(2))
    for i,r in enumerate(stamps):
        for j in range(2):
            diff = B[j]-t[i][j]-(r if j==0 else 0)
            assert diff.denominator%r and diff.numerator%(r*r)==0
    assert abs(Z[0])+2*abs(Z[1]) < Fraction(D,100*H)
    return len(stamps)


def polynomial_check(N=240):
    count=0
    def F(a,c): return a**4+10*a**3*c-12*a*a*c*c+4*a*c**3-2*c**4
    for c in range(2,N+1):
        for a in range(1,c):
            if gcd(a,c)!=1: continue
            b=c-a; f,g=F(a,c),F(b,c)
            assert gcd(f,g)==(27 if a*b*c%3 else 1)
            assert c**4 <= 2*max(abs(f),abs(g)) <= 58*c**4
            w=(a+2*b,-2*a-b,a-b)
            assert sum(w)==0 and a*w[0]+b*w[1]-c*w[2]==0
            assert gcd(gcd(*w[:2]),w[2])==gcd(3,b-a)
            assert gcd(*(z*t for z in w for t in (f,g)))==gcd(3,b-a)*gcd(f,g)
            count+=1
    return count


if __name__ == '__main__':
    found=set(); ns=set(); checks=0
    for p in (37,47,53):
        f,n,c=field_test(p); found|=f; ns|=n; checks+=c
        print('quadratic residue field',p, 'label/order-parameter rows',sorted(f),'nonsplit',sorted(n), 'incidences',c)
    assert len(found)==9 and ns
    print('exact incidences',checks,'CRT congruences',crt_check(),'primitive polynomial cases',polynomial_check())
