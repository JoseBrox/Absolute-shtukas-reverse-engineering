"""IR35. Exact tests of the inverse nomes, cyclotomic modes and separation costs."""
from fractions import Fraction as F
from math import comb

INF = 10**6


def v5(x):
    assert x
    n = 0
    while x % 5 == 0:
        n += 1
        x //= 5
    return n


def units():
    x = F(215, 96)
    result = []
    for z, d in zip((x, x**5, 1-(1-x)**5), (1, 5, 2)):
        a = z / (16*5**d)
        a = a.numerator * pow(a.denominator, -1, 125) % 125
        assert a % 5
        u = 0
        for _ in range(5):
            t = 5**d*u
            # The next factor starts at t^3 and the output is a unit modulo 125.
            u = a * pow(1+t, 8, 125) * pow(1+t*t, -8, 125) % 125
        result.append(u)
    assert result == [48, 48, 73]
    return result


def valuation(c):
    # Evaluate sum c_i zeta^i by first reducing modulo Phi_M.
    M = len(c)
    step = M//5
    e = 4*step
    d = [c[i] - c[e+i % step] for i in range(e)]
    # Then expand in the uniformizer zeta-1. The nonzero terms have
    # pairwise different valuations modulo 1, so there is no cancellation.
    best = INF
    for i in range(e):
        if i >= best:
            break
        w = sum(d[j]*comb(j, i) for j in range(i, e))
        if w:
            best = min(best, e*v5(w)+i)
    return F(best, e) if best < INF else INF


def jets(M, roots, l):
    # Taylor coefficients at zeta^l in the integral group ring.
    a = [[0]*M for _ in range(4)]
    a[0][0] = 1
    for b in roots:
        for i in range(3, -1, -1):
            v = a[i]
            w = a[i-1] if i else [0]*M
            a[i] = [w[k]+v[(k-l) % M]-v[(k-b) % M] for k in range(M)]
    # The factorials through three are units at five.
    return list(map(valuation, a))


def check_at(n, case):
    M = 5**n
    if case == "first":
        roots, j, s = list(range(2*M//5)), 1, 0
        D, h = F(2*(n-1), 5)+F(1, 4), F(1, 4)
        contacts = (1, 2)
    elif n == 1:
        roots, j, s = [0, 1], 1, 0
        D, h, contacts = F(1, 4), F(1, 4), (1,)
    elif n == 2:
        roots, j, s = list(range(5)), 1, 1
        D, h, contacts = F(1, 5), F(1, 4), (7,)
    else:
        roots, j, s = list(range(11))+list(range(1, 6)), 2, 2
        D, h, contacts = F(18, 100), F(1, 20), (31,)
    bounds = []
    for l in range(M):
        a = jets(M, roots, l)
        assert all(w >= D+(j-i)*h for i, w in enumerate(a))
        if l == 1:
            assert a[j] == D and all(w == INF for w in a[:j])
        bounds.append([a[0], a[1], min(a[1:3]), min(a[1:])])
    comparisons = 0
    ties = 0
    for v in contacts:
        q = F(v, M)
        delta = F(1, 20)+F(1, M)
        rho = delta + F(v-1, M)
        A = s+rho+F(j, 4)+D
        assert A < n
        for l in range(M):
            # Two form types, including l=M for the last dZ term.
            z = l+1
            base = (0 if case == "first" else delta)+l*q
            a, b = bounds[l], bounds[z % M]
            costs = [base+a[0], rho+l*q+b[0], rho+l*q+F(5, 4)+b[1]]
            if case == "first":
                costs += [base+v+F(1, 4)+a[1],
                          rho+l*q+v+F(1, 4)+b[1],
                          rho+l*q+v+F(6, 4)+b[2]]
            for i, t in enumerate(costs):
                if t == A:
                    assert (case, n, z, i) == ("last", 2, 1, 2)
                    assert rho + F(1, 20) < min(delta+q+F(1, 20), rho+F(5, 4), 2)
                    ties += 1
                else:
                    assert t > A
                comparisons += 1
            assert l*q+b[j] >= D
            assert l*q+F(5, 4)+b[j+1] > D
    return 4*M, comparisons, ties


def higher():
    moving, modes, wide = 0, 0, 0
    for n in range(4, 8):
        M = 5**n
        a = n//2
        m = 5**a
        h = F(5*m, 4*M)
        D = F(2*m*a, M)
        # Exact termwise lower bounds at all frequencies, by counting
        # differences in a full residue block. Include the double roots.
        per = [5**v5(t) if t else M for t in range(M)]
        for l in range(M):
            cost = 2*sum(min(m, per[(l-i) % M]) for i in range(m))
            assert F(5*cost, 4*M) == D+2*h
            modes += 1
        for v in range(M//5, 7*M//25+1):
            if v % 2 == 0 or v % 5 == 0:
                continue
            q = F(v, M)
            assert F(1, 20)+q+F(1, 2)+D < 1
            assert (m-1)*q+2*h > n-F(1, 2)
            assert min(13*q-2, 4-13*q) > q
            moving += 1
    for n in range(4, 61):
        M = 5**n
        for eps in (F(1, 100), F(1, 10), F(1, 4)):
            for v in (15*n*n//eps+1, int((F(9, 20)-eps)*M)):
                if 15*n*n/eps <= v <= (F(9, 20)-eps)*M:
                    a, m = 0, 1
                    while m*v <= v+n*M:
                        a, m = a+1, m*5
                    assert a < n and F(2*m*a, M) < eps
                    assert (m-1)*v > n*M
                    wide += 1
    return modes, moving, wide


if __name__ == "__main__":
    print("Units modulo 125", units())
    entries = [check_at(n, case) for case in ("first", "last") for n in (1, 2, 3)]
    print("Cyclotomic jets, raw comparisons, strictness tests", tuple(map(sum, zip(*entries))))
    print("Block costs, moving contacts, wide-range tests", higher())
