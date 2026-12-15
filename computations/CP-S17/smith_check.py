"""Support, CP-S17. Finite exact scalar checks for CP-S17-W. Run with Python 3 and assertions enabled."""
from fractions import Fraction
from math import factorial
from collections import Counter

def partitions(d, allowed):
    if not d:
        yield ()
    for i, j in enumerate(allowed):
        if j <= d:
            for tail in partitions(d-j, allowed[i:]):
                yield (j,) + tail

def mul(A, B):
    C = Counter()
    for x, u in A.items():
        for y, v in B.items():
            C[tuple(sorted(x+y))] += u*v
    return C

def substitute(part, Y):
    f = {(): Fraction(1)}
    for j in part:
        f = mul(f, Y[j])
    return f

def generator_maps(p, a, allowed, big):
    b = Fraction(p)**a
    Y = {}
    for j in allowed:
        f = Counter()
        if big:
            # Generalized binomial expansion of H^b in the h basis.
            for part in partitions(j, allowed):
                c = Fraction(1)
                for k in range(len(part)):
                    c *= b-k
                for m in Counter(part).values():
                    c /= factorial(m)
                f[part] = c
        else:
            # Solve the ghost equations for each digit polynomial.
            for i in allowed:
                if i > j:
                    break
                f[(i,)*(j//i)] += b*i/j
                if i < j:
                    for part, c in substitute((i,)*(j//i), Y).items():
                        f[part] -= c*i/j
        Y[j] = f
    return Y

def val(x, p):
    assert x
    def vp(n):
        k = 0
        while n % p == 0:
            k += 1
            n //= p
        return k
    return vp(x.numerator)-vp(x.denominator)

def smith(A, p):
    # Minimal-valuation pivots make the elimination multipliers p-integral.
    out = []
    while A:
        k, i, j = min((val(c,p),i,j) for i,row in enumerate(A)
                      for j,c in enumerate(row) if c)
        out.append(k)
        pivot = A.pop(i)
        A = [[row[l]-row[j]*pivot[l]/pivot[j] for l in range(len(row)) if l!=j]
             for row in A]
    return out

def formula(part, p, a, n):
    e = 0
    for j, m in Counter(part).items():
        if val(j,p)<abs(a):
            f = val(factorial(m),p) if not n else sum(m//p**k for k in range(1,n-val(j,p)))
            e += (abs(a)-val(j,p))*m+f
    return e if a>=0 else -e

def minimum(d,p,a,n):
    if n==0:
        return d*a-val(factorial(d),p) if a<0 else max(0,a-val(d,p))
    c = 0
    for j in range(n):
        d, m = divmod(d,p) if j+1<n else (0,d)
        c += m*(p**j*a-(p**j-1)//(p-1) if a<0 else max(0,a-j))
    return c

D = 8
count = full = 0
for p in (2,3,5):
    for a in range(-2,3):
        for n in range(5):             # n=0 denotes the big tower
            allowed = list(range(1,D+1)) if n==0 else [p**j for j in range(n) if p**j<=D]
            Y = generator_maps(p,a,allowed,n==0)
            for d in range(1,D+1):
                basis = list(partitions(d,allowed))
                rows = [substitute(part,Y) for part in basis]
                actual = smith([[row.get(x,Fraction(0)) for x in basis] for row in rows],p)
                assert actual[0]==minimum(d,p,a,n) and actual[-1]==-minimum(d,p,-a,n)
                count += 1
                assert actual==sorted(formula(part,p,a,n) for part in basis)
                full += 1
print(count, "scalar extreme pairs verified")
print(full, "of those also checked against the entire spectrum")
