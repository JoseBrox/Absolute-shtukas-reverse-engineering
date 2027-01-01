"""Finite verifications for 'Ordered prime costs and a compensator for the cut'.

Python 3.11 or later. Run with assertions enabled. No nonstandard modules.
Exact integer, rational and polynomial checks plus a numerical scale example. These are finite instances,
not constructions of the limiting arithmetic model or a Lean verification.
"""

from fractions import Fraction as F
from itertools import product
from math import ceil, comb, floor, log

if not __debug__:
    raise RuntimeError("run without -O")


def exponent(n, p):
    """p-adic valuation on nonzero integers."""
    assert n
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def check_primitive():
    """Compute intersections with a rank-one left step in two physical rows."""
    cases = 0
    for p in (2, 3, 5, 7):
        # Actual ambient cap, intrinsic cap of the image, radical of [p].
        for width in range(1, 4):
            q = p**width
            image = {p * a % q for a in range(q)}
            intrinsic = {p * a % (q * p) for a in range(q)}
            radical = {a for a in range(q) if p * a % q == 0}
            assert len(intrinsic) == p * len(image) == q
            assert len(radical) == p
            if width > 1:
                assert {a % p for a in radical} == {0}
        for b1 in range(-2, 3):
            for b2 in range(-2, b1 + 1):
                for left, right in product((0, 1, p, p**2), repeat=2):
                    # Right has jumps b1,b2 on (1,right),(0,1). Left is (1,left).
                    k = b1 - b2 if left == right else exponent(left - right, p)
                    predicted = min(b1, b2 + k)
                    J = max(abs(b1), abs(b2), 1)
                    for width in (J, J + 1):
                        q = p**(2 * width)
                        # Ray of the left line intersected with the actual Rees lattice.
                        # The first divisibility holds throughout the enumeration.
                        count = sum(
                            ((left - right) * x) % p**(width - b2) == 0
                            for x in range(0, q, p**(width - b1))
                        )
                        assert count == p**(width + predicted)
                    cases += 1
    print("Physical primitive intersections at two widths:", cases)


def check_local_sum():
    """Threshold proof for multiple digits and repeated heights."""
    cases = 0
    for m in range(1, 6):
        heights = [2 * 3**j for j in range(m)]
        for counts in product(range(4), repeat=m):
            slopes = [u for u, r in zip(heights, counts) for _ in range(r)][::-1]
            mass = sum((j + 1) * u for j, u in enumerate(slopes))
            separate = sum(
                min(u, v) * min(j + 1, r)
                for u, r in zip(heights, counts)
                for j, v in enumerate(slopes)
            )
            pairs = sum(heights[i] * counts[i] * counts[j]
                        for i in range(m) for j in range(i + 1, m))
            assert separate == mass + pairs
            cases += 1

    # Cases with the actual inert phase and positions x, S*x, S^2*x.
    for S, c in product((11, 19, 23), range(1, 61)):
        sheets = (1, -1, 1)
        slopes = [S*S] * c + [S] * c + [1] * c
        u = [sum(slopes[j:]) for j in range(3 * c)]
        assert u[:c] == [(c - j) * S**2 + c*(S + 1) for j in range(c)]
        assert sum(u) * 2 == c*((c+1)*S**2 + (3*c+1)*S + 5*c+1)
        for swap in (True, False):
            matches = sum(
                S**i for i in range(3) for j in range(i+1, 3)
                if sheets[i] * ((-1 if swap else 1)**(j-i)) == sheets[j]
            )
            assert matches == (S + 2 if swap else 1)
    print("Orbit counts and inert-phase checks:", cases, 180)


def count(x, h, q=5, scale=1):
    """Count active integer indices without iterating over them."""
    if h == 0:
        return 0
    low = max(h, floor(2*h*scale/x))
    return max(0, min(2*h, floor(2*q*h*scale/x)) - low)


def end(n, h):
    return (7*n + 5*h) // 6


def count_star(x, n, h):
    a = end(n, h)
    return max(0, min(a, floor(10*n/x)) - max(a-h, floor(2*n/x)))


def check_masks():
    """The functions are left continuous. Test at every right endpoint."""
    tested = 0
    for n in list(range(1, 21)) + [25, 32, 47]:
        # Original mask superlevels from the actual tent.
        critical = {F(1), F(2), F(5), F(10)}
        for h in range(1, n + 1):
            critical.update(F(t*h, k) for t in (2, 10) for k in range(h+1, 2*h+1))
        for x in critical:
            counts = [count(x, h) for h in range(n+1)]
            assert counts == sorted(counts)
            # Each j first appears at a unique h, with Gamma = n - h there.
            if n <= 7:
                for j in range(counts[-1]):
                    h = next(i for i, c in enumerate(counts) if c > j)
                    stairs = sum(c > j for c in counts[:-1])
                    assert stairs == n - h
                    for order in range(34*n):
                        assert max(0, 32*n-order+2*stairs) == max(0, 34*n-order-2*h)
        # Compare odd-endpoint approximation with exact mask, including edges.
        prev = set()
        for h in range(1, n + 1):
            a = end(n, h)
            low = a - h
            indices = set(range(low+1, a+1))
            assert prev < indices <= set(range(n+1, 2*n+1))
            prev = indices
            u, cap = a//2, h - (a % 2)
            tests = {F(1, 2), F(1), F(2), F(5), F(10), F(20)}
            for q, k, scale in ((5, u, F(n, u)), (5, low, F(n, low)),
                                (20, cap, F(1, 2)), (5, n, 1)):
                tests.update(F(t*k*scale, l) for t in (2, 2*q) for l in range(k+1, 2*k+1))
            for x in tests:
                exact = count_star(x, n, h)
                outer = count(x, n)
                assert 0 <= exact <= outer
                approx = min(count(x, u, scale=F(n, u)), count(x, low, scale=F(n, low)),
                             count(x, cap, 20, F(1, 2)))
                assert 0 <= exact - approx <= (a % 2)
                if 1 < x <= 5:
                    assert exact + count_star(5*x, n, h) == h
                    if x <= 2:
                        first = min(h, max(0, a-floor(2*n/x)))
                        target = max(0, min(h, n*(2-F(2, 1)/x)-F(5*(n-h), 6)))
                        assert exact == first and abs(exact - target) < 1
                        assert count(5*x, n) == n - outer
                        merged = sorted(list(range(1, outer+1)) +
                                        [5*j for j in range(1, n-outer+1)], reverse=True)
                        # Cost of rounding the stationary point is bounded independently of n.
                        v = exact
                        z = v*outer - v*(v-1)//2
                        z += 5*((h-v)*(n-outer) - (h-v)*(h-v-1)//2)
                        assert 0 <= sum(merged[:h]) - z <= 18
                tested += 1
    print("Stack intersections and sorted positions:", tested)


def pmul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i+j] += x*y
    return out


def peval(p, t):
    return sum(c*t**i for i, c in enumerate(p))


def integrate_scores(a):
    """Integrate in tau at fixed a by polynomial arithmetic."""
    def W(v):
        return a*v[0] + 5*(1-a)*v[1] - (v[0]**2 + 5*v[1]**2)/2

    def segment(lo, hi, v):
        # The difference of scores is quadratic, determined by three values.
        def val(t):
            r = v(t)
            return W((r, t-r)) - W((a*t, (1-a)*t))

        u, y, z = [val(F(i)) for i in range(3)]
        b = (z - 2*y + u)/2
        poly = pmul([u, y-u-b, b], [F(34, 8), -F(1, 4)])
        return sum(c*(hi**(i+1)-lo**(i+1))/(i+1) for i, c in enumerate(poly))

    below = a <= F(5, 6)
    b = 1 - 6*a/5 if below else 6*a-5
    return (segment(F(0), b, lambda t: 0*t if below else t)
            + segment(b, F(1), lambda t: a-5*(1-t)/6))


def integral_pieces(poly, lo, hi):
    """Integral of 2 P(a)/(2-a)^2 as rational plus coefficient of log((2-lo)/(2-hi))."""
    # y = 2 - a
    coeff = [sum(2*c*comb(j, k)*2**(j-k)*(-1)**k
                 for j, c in enumerate(poly) if j >= k)
             for k in range(len(poly))]
    r = sum(c*((2-lo)**(k-1)-(2-hi)**(k-1))/(k-1)
            for k, c in enumerate(coeff) if k != 1)
    return r, coeff[1]


def ln_interval(x, n=25):
    """Use the atanh series and bound all omitted denominators by the first."""
    t = (x-1)/(x+1)
    assert 0 < t < 1
    v = 2*sum(t**(2*i+1)/(2*i+1) for i in range(n))
    return v, v + 2*t**(2*n+1)/((2*n+1)*(1-t**2))


def check_improvement():
    sq = pmul([-5, 6], [-5, 6])
    p = pmul(sq, [0, F(55, 400), F(1, 400)])
    q = pmul(sq, [F(12, 16), -F(13, 16), F(1, 16)])
    split = F(5, 6)
    # After integration every piece has degree <= 4. Five points suffice.
    for poly, lo, hi in [(p, F(0), split), (q, split, F(1))]:
        for i in range(5):
            a = lo+(hi-lo)*i/4
            assert integrate_scores(a) == peval(poly, a)
    r0, b0 = integral_pieces(p, F(0), split)
    r1, b1 = integral_pieces(q, split, F(1))
    # log(2/(7/6)) appears with coefficient b0.
    assert (r0+r1, b0, b1-b0) == (F(136, 15), -F(12467, 200), F(11123, 50))
    u, v = ln_interval(F(2))
    w, z = ln_interval(F(7, 6))
    lower = r0+r1 + b0*v + (b1-b0)*w
    upper = r0+r1 + b0*u + (b1-b0)*z
    assert F("0.1516974008") < lower < upper < F("0.1516974009")
    print("Sharp leading difference in (0.1516974008, 0.1516974009)")


def check_digits():
    """Conditional digit equivalence in a whole box for both choices of the carrier."""
    total = 0
    S, B0, Q0 = 11, 14, 101
    for n in (1, 2):
        L = S**(9*n)
        r = 30*n
        M = Q0**r
        ex = [2*n, n]
        q, q1 = [5**u for u in ex]
        w0 = next(w for w in range(q) if (w*w+1) % q == 0)
        for w in [w0, q-w0]:
            k = pow(w, -1, q)
            if k % Q0 == 0:
                k += q
            l = B0 * L
            # A and a here are two-dimensional integer residues.
            def inv(v):
                s = v[0] * pow(2*l, -1, M)
                t = v[1] * pow(2*k*l, -1, M)
                return ((s+t) % M, (s-t) % M)

            base = (7*q, 13*q1)
            translate = lambda x, y: (l*(x+y), l*k*(x-y))
            raw = translate(*base)
            # Make the actual record short independently of its chosen calibration residue.
            v0 = (raw[0] % M, raw[1] % M)
            assert inv(v0) == base
            reads = set()
            for x, y in product(range(q), range(q1)):
                d = translate(x, y)
                v = tuple(a+b for a, b in zip(v0, d))
                assert all((u-b) % (B0*L) == 0 for u, b in zip(v, v0))
                a = inv(v)
                assert a == (base[0]+x, base[1]+y)
                pair = ((v[0]+w*v[1]) % q, (v[0]-w*v[1]) % q1)
                reads.add(pair)
                for i, sign in enumerate((1, -1)):
                    for depth in range(1, ex[i]+1):
                        mod = 5**depth
                        u = pair[i] - v0[0] - sign*w*v0[1]
                        assert u*pow(2*l, -1, mod) % mod == (x, y)[i] % mod
                        assert a[i]//mod == base[i]//mod + (x, y)[i]//mod
                total += 1
            assert len(reads) == q*q1
    print("Conditional changes of both Gaussian carrier reads:", total)


def check_house():
    # A finite check of the elementary parameter margins. This is not a
    # computation of a source universal constant or a witness on 2^d blocks.
    S, Q0, Q, w = 1000003, 101, 20011, 34
    assert S % 4 == 3
    for p in (Q0, S, Q):
        assert all(p % l for l in range(2, 1 + int(p**0.5)))
    n = S**800
    d = 16*n
    assert 3 <= w and Q**(6*w+2) <= d
    assert (w+9)*log(Q) < Q
    # Logarithmic interval for y with an upper bound on the rounding error.
    y0 = 400*log(S) + 1.5*log(5)
    y1 = y0 + 1
    assert y1 < log(n) and y1 < Q < y0*y0
    assert w*16*log(Q) < y0 < y1 < (w+2)*16*log(Q)
    assert 3*log(y1)+y1/64 < w*log(Q)/2
    assert 2*log(5)+18*log(S) < 400*log(S)/2
    assert 9*log(S) > 1.5*log(5)+log(Q0)+log(2)
    assert 3*log(Q) < log(n)
    print("Numerical check of auxiliary and fixed-place scale margins passed")


if __name__ == "__main__":
    check_primitive()
    check_local_sum()
    check_masks()
    check_improvement()
    check_digits()
    check_house()
