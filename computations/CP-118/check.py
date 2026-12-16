"""CP-118. Python 3.12.16 standard library. Run with assertions enabled."""
from itertools import product, combinations
from math import comb, factorial
from fractions import Fraction as Q


def block(degrees, scales):
    words = list(product(*(range(d+1) for d in degrees)))
    w = [sum(a*(d-2*i) for a, d, i in zip(scales, degrees, idx)) for idx in words]

    def entry(row, col):
        ans = 1
        for i, j in zip(row, col):
            ans *= comb(j, i)
        return ans

    return w, [[entry(i, j) for j in words] for i in words]


def multiply(A, B, p):
    return [[sum(x*y for x, y in zip(row, col)) % p for col in zip(*B)]
            for row in A]


def iso(p, string):
    left = block([1]*3, [1]*3) if p == 2 else block([1, 2, 2], [1]*3)
    small = block([1], [1]) if p == 2 else block([1, 2], [1, 1])
    rhs = [small, small, block([p-1, 1], [1, p])]
    w, U = left
    n = len(w)
    V = [[0]*n for _ in w]
    v = []
    for weights, matrix in rhs:
        j = len(v)
        for i, row in enumerate(matrix):
            V[j+i][j:j+len(row)] = row
        v.extend(weights)
    assert len(v) == n
    data = iter(map(int, string))
    A = [[next(data) if x == y else 0 for y in v] for x in w]
    assert next(data, None) is None
    assert multiply(U, A, p) == multiply(A, V, p)
    for j in range(n):
        k = next(k for k in range(j, n) if A[k][j] % p)
        A[j], A[k] = A[k], A[j]
        for k in range(j+1, n):
            A[k] = [(x*A[j][j]-y*A[k][j]) % p for x, y in zip(A[k], A[j])]
    print("Frobenius block at", p, "rank", n, "weight and shear verified")


def numbers():
    def log_upper(p):
        t = Q(p-1, p+1)
        return 2*(sum(t**(2*i+1)/(2*i+1) for i in range(25)) +
                  t**51/(51*(1-t*t)))

    for p, r, d, c in [(2, "0.98071", "0.19546", "0.427"),
                       (3, "0.95406", "0.29961", "0.106")]:
        lower = Q(2*(p-1), p+1)/log_upper(p)
        assert lower > Q(r)**2 and 1-lower < Q(d)**2
        assert Q(r) > Q(c) and (Q(r)-Q(c))**2 > 8*Q(d)**2
        assert 3*Q(d) < 1

    def atan(k, n):
        return sum(Q((-1)**i, (2*i+1)*k**(2*i+1)) for i in range(n+1))

    pi0 = 16*atan(5, 11)-4*atan(239, 4)
    pi1 = 16*atan(5, 12)-4*atan(239, 3)
    lo, hi = Q("0.39894228"), Q("0.39894229")
    assert 2*pi1*lo**2 < 1 < 2*pi0*hi**2

    def integral(x, n):
        return sum(x*(-x*x/2)**j/((2*j+1)*factorial(j)) for j in range(n+1))

    a, b = Q("0.430"), Q("0.431")
    assert hi*integral(a, 16) < Q(1, 6) < lo*integral(b, 15)
    angle = Q("0.197")
    assert 1-angle**2/2+angle**4/24 < Q("0.98071")
    exp = sum((-a*a/2)**j/factorial(j) for j in range(17))
    assert Q(1, 2)-hi*integral(3*b, 16)-3*angle*exp/(2*pi0) > Q("0.012")
    assert (5-b)/Q("0.300") > Q("15.2")
    # e^(-1/2) bounded from below by odd Taylor partial sum.
    t = sum(Q((-1)**j, 2**j*factorial(j)) for j in range(12))
    assert sum(Q(3**j, factorial(j)) for j in range(10)) > 20
    assert Q(17, 20)*Q(15, 226)*lo*t**225 > Q(1, 10**51)
    print("Rational bounds on both variances and both balanced rank excesses passed")


def dyadic():
    # A mask is a set of words y. H is the list of nonzero linear tests.
    H = [sum(1 << y for y in range(16) if (y & z).bit_count() % 2)
         for z in range(1, 16)]
    total = retained = survivors = 0
    for pivots in combinations(range(16), 7):
        total += 1
        S = sum(1 << x for x in pivots)
        if any((S & h).bit_count() > 4 for h in H):
            continue
        retained += 1
        full = [h for h in H if (S & h).bit_count() == 4]
        allowed = {x: 65535 ^ S for x in pivots}
        for h in full:
            for x in pivots:
                if not (h >> x & 1):
                    allowed[x] &= ~h
        if all(allowed[x] & h for x in pivots for h in full if h >> x & 1):
            survivors += 1
    assert (total, retained, survivors) == (11440, 400, 0)
    # Independent check using sets, quotient by linear relabelling unnecessary.
    sides = [{j for j in range(16) if bin(i & j).count('1') % 2}
             for i in range(1, 16)]
    counts = [0, 0]
    for seq in combinations(range(16), 7):
        S = set(seq)
        if max(len(S & h) for h in sides) > 4:
            continue
        counts[0] += 1
        tight = [h for h in sides if len(h & S) == 4]
        if all(any(all(x in q for q in tight if y in q) for y in h-S)
               for h in tight for x in h & S):
            counts[1] += 1
    assert counts == [retained, survivors]
    print("Dyadic pivot sets:", total, "initial,", retained, "after ranks,",
          survivors, "after support, both checks agree")


def common_moduli():
    # A finite analogue with any retained rank k. Compare the next global
    # invariant factor with the local quantiles and with a direct gcd of minors.
    from math import prod, gcd
    count = 0
    for M in (4, 6, 12, 18, 30):
        for entries in ((1, 2), (3, 5), (4, 8), (6, 15), (2, 9), (1, 30)):
            capped = [gcd(a, M) for a in entries]
            for m in (1, 2, 3):
                diag = [prod(t) for t in product(capped, repeat=m)]
                size = len(diag)
                det = prod(diag)
                previous = 1
                for k in range(size):
                    g = gcd(*(prod(t) for t in combinations(diag, k+1)))
                    j = g // previous
                    previous = g
                    local = 1
                    for p in (2, 3, 5):
                        power = p
                        while sum(a % power != 0 for a in diag) <= k:
                            local *= p
                            power *= p
                    assert j == local and M**m % j == 0
                    assert j**(size-k) <= det
                    count += 1
    print("Capped tensor powers:", count, "common moduli checked by minors")


def tree():
    def P(d, n, j):
        return 0 if j%2 else d**((n-j)//2)
    count = 0
    for d, m, n in product(range(-4, 5), range(4, 12, 2), range(4, 12, 2)):
        for a, b in product(range(m), range(n)):
            x = P(d, m, a)*P(d, n, b) + d*P(d, m, a+1)*P(d, n, b+1)
            assert x == d*P(d, m+n-2, a+b)
            count += 1
    print("Equalizer contractions:", count, "coordinates by weight")


if __name__ == "__main__":
    iso(2, "11010111111110111011")
    iso(3, "1021001011111000110202012010110210220220022200110201202001221000210111")
    numbers()
    dyadic()
    common_moduli()
    tree()
