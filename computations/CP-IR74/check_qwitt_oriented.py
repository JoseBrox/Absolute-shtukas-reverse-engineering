"""Exact ghost-index checks for oriented q-Witt graph ideals. Standard library."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, gcd


def r(p, i):
    return 1 if not i else p**i - p**(i-1)


def mod_length(columns, p, bound):
    """p-adic lattice colength via invertible row operations modulo p^bound."""
    mod = p**bound
    length = 0
    n = len(columns[0])
    rows = [{i: x % mod for i, x in enumerate(column) if x % mod}
            for column in columns]
    while n:
        assert mod > 1
        pivots = {}
        remaining = []
        for row in rows:
            for j, old in pivots.items():
                c = row.get(j, 0)
                if c:
                    for i, x in old.items():
                        t = (row.get(i, 0) - c*x) % mod
                        if t:
                            row[i] = t
                        else:
                            row.pop(i, None)
            j = next((i for i, x in row.items() if x % p), None)
            if j is None:
                if row:
                    remaining.append(row)
                continue
            c = pow(row[j], -1, mod)
            pivots[j] = {i: (c*x) % mod for i, x in row.items()}
        for row in remaining:
            for j, old in pivots.items():
                c = row.get(j, 0)
                if c:
                    for i, x in old.items():
                        t = (row.get(i, 0) - c*x) % mod
                        if t:
                            row[i] = t
                        else:
                            row.pop(i, None)
            assert all(x % p == 0 for x in row.values())
        n -= len(pivots)
        length += n
        rows = [{i: x // p for i, x in row.items()} for row in remaining if row]
        mod //= p
    return length


# C = Z_p[eta,pi]/(P(eta), pi^e-p), P monic irreducible modulo p.
@lru_cache(None)
def power_eta(poly, n):
    f = len(poly)
    row = [1] + [0]*(f-1)
    for _ in range(n):
        row = [v - a*row[-1] for v, a in zip([0] + row, poly)]
    return row


@lru_cache(None)
def q_power(p, i, b):
    """q^b in the polynomial basis modulo Phi_{p^i}."""
    if i == 0:
        return (1,)
    m = r(p, i)
    b %= p**i
    v = [0]*m
    if b < m:
        v[b] = 1
    else:
        for u in range(b - m, m, p**(i-1)):
            v[u] = -1
    return tuple(v)


@lru_cache(None)
def q_times_T(p, i, b, alpha):
    v = [0]*r(p, i)
    for k in range(alpha+1):
        c = (-1)**(alpha-k) * comb(alpha, k)
        for t, x in enumerate(q_power(p, i, b+k)):
            v[t] += c*x
    return tuple(v)


@lru_cache(None)
def ghost_columns(p, e, poly, j, level, alpha, marked):
    """V^(j-level) (q-1)^alpha times the monomial lifts in M_level or J_level."""
    f = len(poly)
    result = []
    for i in range(level+1):
        for a, b, t in product(range(e), range(f), range(r(p, i))):
            column = []
            for l in range(j+1):
                row = [0]*(r(p, l)*f*e)
                if l <= i:
                    d = p**(i-l)
                    # Marked lifts of the ideal (pi) use p instead of 1 in slot a=0.
                    exponent, a0 = divmod(d*a, e)
                    scalar = p**(j-i+exponent+(d if a == 0 and marked else 0))
                    y = power_eta(poly, d*b)
                    for c, u in enumerate(q_times_T(p, l, t, alpha)):
                        for b0, v in enumerate(y):
                            row[(c*e+a0)*f+b0] = u*v*scalar
                column.extend(row)
            result.append(column)
    return result


def ideals(p, e, poly, j):
    f = len(poly)
    if f > 1:
        # Only quadratics and cubics are used. Checking no root suffices.
        assert f <= 3 and all(
            (x**f + sum(a*x**i for i, a in enumerate(poly))) % p
            for x in range(p))
    def cols(i, alpha=0, marked=False):
        return ghost_columns(p, e, poly, j, i, alpha, marked)
    ambient = e*f*(p**j-1)//(p-1)
    M = cols(j)
    J = cols(j, marked=True)
    for prec in (j+3, j+5):
        assert mod_length(M, p, prec) == ambient
        assert mod_length(J, p, prec) == ambient + f*p**j
        assert mod_length(J+cols(j, r(p, j)), p, prec) == ambient + f*p**j
    count = 0
    for bits in product(range(2), repeat=j):
        B = J[:]
        for i in range(j+1):
            alpha = sum(r(p, i-k)*bits[k-1] for k in range(1, i+1))
            B += cols(i, alpha)
        target = ambient + f*sum(p**(j-k) for k, x in enumerate(bits, 1) if x)
        for prec in (j+3, j+5):
            assert mod_length(B, p, prec) == target
        count += 1
    return count


def order(p, m):
    if m == 1:
        return 1
    a = p % m
    k = 1
    while a != 1:
        k += 1
        a = a*p % m
    return k


def cyclotomic(m, p):
    """All Frobenius powers and all label pairs in a ramified abelian example."""
    prime_to_p = m
    while prime_to_p % p == 0:
        prime_to_p //= p
    f = order(p, prime_to_p)
    G = [i for i in range(1, m) if gcd(m, i) == 1]
    d = len(G)
    e = sum((x-1) % prime_to_p == 0 for x in G)
    count = 0
    for a in G:
        prev = None
        for k in range(2*f+1):
            # Powers of the residue of zeta_m have order prime_to_p.
            spa = a * pow(p, k, prime_to_p)
            match = {b for b in G if all((t*(spa-b)) % prime_to_p == 0
                                         for t in range(d))}
            assert len(match) == e
            assert (a in match) == (k % f == 0)
            if k:
                nxt = Counter(c for b in prev for c in G if (b*p-c) % prime_to_p == 0)
                assert nxt == Counter({b: e for b in match})
            prev = match
            count += d
    assert d % (e*f) == 0
    return count


def main():
    local = [(2, (0,), 5), (2, (1, 1), 4), (2, (1, 1, 0), 3),
             (3, (0,), 3), (3, (1, 0), 3), (5, (0,), 2), (5, (2, 0), 2)]
    checks = count = 0
    for p, poly, limit in local:
        for e in range(1, 2*p+1):
            for j in range(1, limit+1):
                if p**j*e*len(poly) <= 144:
                    checks += ideals(p, e, poly, j)
                    count += 1
    labels = sum(cyclotomic(m, p) for m in (5, 7, 8, 9, 15, 20, 24, 72)
                 for p in (2, 3, 5, 7, 11))
    print("Local rings and depths", count, "filters", checks, "oriented labels", labels)


if __name__ == "__main__":
    main()
