"""Finite cyclotomic--Eisenstein ring verification for fractional Tate depths."""
from math import gcd
from fractions import Fraction
from sympy import Poly, symbols

P = 7
N = P*P
LIMIT = 1000
SIGMA = [0]*(LIMIT+1)
for divisor in range(1, LIMIT+1):
    for multiple in range(divisor, LIMIT+1, divisor):
        SIGMA[multiple] += divisor**5


def valuation(x, p):
    if not x:
        return 10**6
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def build_chords(p, d, clear, prec):
    """Evaluate the four truncated scalar series at pi^d*z^i, z of order N.

    Store terms by residue exponents of pi with pi^N=p; z^N=1 initially.
    All arithmetic is done before the final reduction by Phi_N.
    """
    mod = p**prec
    entries = [[[0]*N for _ in range(N)] for _ in range(4)]
    for column in range(2):
        for k in range(1, LIMIT+1):
            if column == 0 and k % 2 == 0:
                continue
            n = k if column == 0 else 2*k
            dv = valuation(k, p)
            power, i = divmod(d*n, N)
            exp = clear+power-dv
            if exp >= prec:
                continue
            assert exp >= 0
            two = valuation(k, 2)
            norm = SIGMA[k] if column == 0 else (2**(5*two))*SIGMA[k//(2**two)]
            scalar = (norm * pow(k//p**dv, -1, mod) * p**exp) % mod
            for row in (0, 1):
                poly = entries[2*row+column][i]
                j = ((1+row)*n) % N
                poly[0] = (poly[0]-scalar) % mod
                poly[j] = (poly[j]+scalar) % mod
    return entries


def leading_det(p, d):
    clear = 0
    while p**clear <= LIMIT:
        clear += 1
    prec = 2*clear+4
    mod = p**prec
    rows = build_chords(p, d, clear, prec)
    det = [[0]*N for _ in range(N)]
    # Multiply the four independently accumulated sums in the truncated ring.
    for left, right, sign in ((0,3,1),(1,2,-1)):
        lx = [[(j,w) for j,w in enumerate(a) if w] for a in rows[left]]
        rx = [[(j,w) for j,w in enumerate(a) if w] for a in rows[right]]
        for i, a in enumerate(lx):
            for j, b in enumerate(rx):
                carry, index = divmod(i+j,N)
                dest = det[index]
                factor = sign*(p if carry else 1)
                for r, x in a:
                    for s,y in b:
                        k = (r+s)%N
                        dest[k] += factor*x*y
    # Phi_49(z)=1+z^7+...+z^42. Check the winning polynomial is a
    # UNIT in the full primitive unramified algebra, covering every embedding.
    best = None
    bestpoly = None
    for i, row in enumerate(det):
        for j in reversed(range(N-P,N)):
            x = row[j]
            for k in range(j-P,-1,-P):
                row[k] -= x
        coeffs = [x % mod for x in row[:N-P]]
        u = min(valuation(x,p) for x in coeffs)
        if u >= prec:
            continue
        order = Fraction(i,N)+u-2*clear
        if best is None or order < best:
            best = order
            bestpoly = [(x//p**u)%p for x in coeffs]
    x = symbols('x')
    winning = Poly.from_list(list(reversed(bestpoly)), gens=x, modulus=p)
    cyclo = Poly.from_dict({(j,):1 for j in range(0,N,P)},gens=x,modulus=p)
    assert winning.gcd(cyclo).degree() == 0
    return best


def minimum(p, x):
    return min((p**a*x-a,a) for a in range(20))


def case(p, d):
    obs = leading_det(p,d)
    x = Fraction(d,N)
    if p == 2:
        expected = 3*x
        pair = (1,2)
    else:
        f,a = minimum(p,x)
        g,b = minimum(p,2*x)
        expected = f+g
        pair = p**a,2*p**b
    assert obs == expected, (p,d,obs,expected)
    print(f"p={p:2}, d={d:2}, exponents {pair}, exact raw valuation minus v(6144): {obs}")


def integrality_bound_regressions():
    Ps = (7,11,13,17,19)
    primes = (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,
              73,79,83,89,97,101,103,127,149,173,199,251,257,353,401)
    tests = 0
    for hecke in Ps:
        order = hecke**2
        for p in primes:
            if p == hecke:
                continue
            for d in (1,2,3,4,5,6,9,13,17,27,51,100):
                delta = Fraction(d,order)
                v1,a = minimum(p,delta)
                v2,b = minimum(p,2*delta)
                n,m = p**a,2*p**b
                assert len({0,n%order,m%order}) == 3
                for extra in (1,2):
                    e = extra*order//gcd(d,order)
                    base,_ = minimum(p,Fraction(1,e))
                    if p>4*d:
                        if p-1<e:
                            assert v1-base < 1 and v2-base < 1
                        else:
                            assert max(v1-base,v2-base) <= 2*delta
                    tests += 1
    print(f"Checked {tests} coefficientwise index and Fourier character bounds.")


def equal_prime_fourier():
    for p in (7,11,13,17,19):
        n = p*p
        # Unnormalized Fourier projection: sum z^(j(s-r)), reduce in Z[z]/Phi_(p^2).
        for r in (1,2):
            for exponent in range(1,2*n+3):
                raw = [0]*n
                for j in range(n):
                    raw[j*(exponent-r)%n] += 1
                for j in reversed(range(n-p,n)):
                    for k in range(j-p,-1,-p):
                        raw[k] -= raw[j]
                assert raw[:n-p] == [n*int(exponent%n==r)]+[0]*(n-p-1)
                if exponent%n==r:
                    assert exponent % p and (exponent%2 or exponent//2%p)
        degrees = [[min(m for m in range(1,2*n+1) if m%n==r and m%2==parity)
                    for parity in (1,0)] for r in (1,2)]
        assert degrees == [[1,n+1],[n+2,2]]
    print("Equal-prime characteristic-zero Fourier projections verified at five Hecke primes.")


if __name__ == "__main__":
    equal_prime_fourier()
    integrality_bound_regressions()
    # For n>1000: n/49 - log_2(n)>10 and increasing, while all
    # other single-series terms have order >= -6; hence omitted joint terms
    # exceed 4, above every determinant valuation checked here.
    assert LIMIT/N-10 > 10
    for p in (2,3,5,11,13,17,19,23,29,31,37,41,43,47,53):
        case(p,1)
    for p,d in ((2,7),(3,2),(3,7),(5,3),(37,2)):
        case(p,d)
