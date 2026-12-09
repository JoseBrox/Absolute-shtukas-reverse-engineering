"""Verify the global modulus-sixteen middle-class calculation for E_96/215."""
from c26_tame_field import Field
from check_c26_primal import symmetric_column, bits
import numpy as np

def sign(v, w):
    a, b = (v.eq(w), v.eq(-w))
    assert a != b, ('sign ambiguous or absent', v.v, v.prec, w.v, w.prec)
    return int(b)

def add(P, Q, lam):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if P is Q:
        assert not y.eq(-y), 'doubling ball meets the 2-torsion locus'
        m = (3 * x * x - 2 * (lam + 1) * x + lam) / (2 * y)
    else:
        assert not x.eq(u), 'different x coordinates must be separated'
        m = (v - y) / (u - x)
    xx = m * m + (lam + 1) - x - u
    return (xx, m * (x - xx) - y)

def equal(P, Q):
    if P is None or Q is None:
        return P is Q
    return all((v.eq(w) for v, w in zip(P, Q)))

def point_half(P, lam):
    x, y = P
    roots = [x.sqrt(), (x - 1).sqrt(), (x - lam).sqrt()]
    h = sign(roots[0] * roots[1] * roots[2], -y)
    if h:
        roots[0] = -roots[0]
    a, b, c = roots
    q = a * b + b * c + c * a
    half = (x + q, -y - (a + b + c) * q)
    assert equal(add(half, half, lam), P)
    return half

def make_mult(P8, P4, P2, lam):
    pp = [None, P8, P4, add(P8, P4, lam), P2]
    return pp + [(x, -y) for x, y in reversed(pp[1:4])]

def actpt(P, g):
    return tuple((z.act(g) for z in P))

def cochain(p, N, alternative=False):
    """Identify the tame and Frobenius actions by matching E[8] points and radical signs."""
    K = Field(p, N)
    lam = K.integer(96) / 215
    r, s = (lam.sqrt(), (1 - lam).sqrt())
    if alternative:
        r, s = (-r, -s)
    z = K.ball(K.i8)
    i = z * z
    A4 = (r, i * r * (r - 1))
    B4 = (s + 1, s * (s + 1))
    A2 = (K.integer(0), K.integer(0))
    B2 = (K.integer(1), K.integer(0))
    assert equal(add(A4, A4, lam), A2) and equal(add(B4, B4, lam), B2)
    A8, B8 = (point_half(A4, lam), point_half(B4, lam))
    aa = make_mult(A8, A4, A2, lam)
    bb = make_mult(B8, B4, B2, lam)
    points = {(a, b): add(P, Q, lam) for a, P in enumerate(aa) for b, Q in enumerate(bb)}
    t = K.integer(15).sqrt().sqrt().sqrt()
    if alternative:
        t = z * t
    sd = t ** 4
    roots = [(160 + sd).sqrt(), (45 + 7 * sd).sqrt()]
    square_a = [215 * s, 24 / r]
    for root, conjugate, sa in zip(roots, (160 - sd, 45 - 7 * sd), square_a):
        assert (root ** 2 * conjugate).eq(sa ** 2)
    mats = []
    vals = []
    for g in ('T', 'F'):
        cols = []
        for P in [A8, B8]:
            want = actpt(P, g)
            candidates = [j for j, Q in points.items() if equal(Q, want)]
            assert len(candidates) == 1, (p, g, candidates, want[0].prec, want[1].prec)
            cols.append(candidates[0])
        M = np.array(cols, dtype=int).T
        a, b, c, d = M.flatten()
        kap = [j for j in range(8) if t.act(g).eq(z ** j * t)]
        assert len(kap) == 1
        e = kap[0] % 2
        h = [sign(root.act(g), sa / root if e else root) for root, sa in zip(roots, square_a)]
        vals.append(np.array([4 * h[0], 4 * h[0], kap[0], 4 * h[1], 4 * h[1]]))
        mats.append(M)
        ch = 1 if g == 'T' else p
        assert (a * d - b * c - ch) % 8 == 0, (p, g, M, ch)
        assert np.array_equal(M % 2, np.eye(2, dtype=int))
        assert np.array_equal((M - np.eye(2, dtype=int)) // 2 % 2, np.array([[sign(i.act(g), i), sign(s.act(g), s)], [sign(r.act(g), r), 0]])), (p, g, M)
    u, fr = mats
    assert np.array_equal(fr @ u % 8, np.linalg.matrix_power(u.astype(object), p) @ fr % 8)
    return (mats, vals)

def local_relator(p, N, alternative):
    (u, fr), (w, y) = cochain(p, N, alternative)

    def symmetric(m):
        return np.array([symmetric_column(*map(int, m.flatten()), j) for j in range(5)], dtype=np.int64).T % 16
    inertia = symmetric(u)
    frobenius = p * symmetric(fr) % 16
    power = np.eye(5, dtype=np.int64)
    series = np.zeros((5, 5), dtype=np.int64)
    for _ in range(p):
        series = (series + power) % 16
        power = inertia @ power % 16
    error = ((frobenius - series) @ w + (np.eye(5, dtype=np.int64) - power) @ y) % 16
    assert np.all(error % 8 == 0)
    return int(bits(error // 8))

def verify_place(p):
    reference = local_relator(p, 5, False)
    alternative = local_relator(p, 4, True)
    assert reference == alternative
    return (p, reference)
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    from functools import reduce
    from operator import xor
    from check_c26_primal import block, primary, secondary, tertiary, UNITS, rref, quotient
    with ProcessPoolExecutor(max_workers=5) as pool:
        result = dict(pool.map(verify_place, [3, 5, 7, 17, 43]))
    assert result == {3: 22, 5: 9, 7: 6, 17: 2, 43: 5}
    local = [reduce(xor, result.values()), *result.values(), 0]
    target = block([bits((x >> i for x in local)) for i in range(5)])
    lower = rref([primary(j, d) for j in range(5) for d in UNITS] + [secondary(2, d) for d in UNITS])
    full = rref(lower + [tertiary(j, d) for j in (0, 4) for d in UNITS])
    assert len(lower) == 17 and len(full) == 20
    assert target == primary(1, 10) ^ primary(3, 21930) ^ secondary(2, 3) ^ tertiary(0, 2)
    assert target == primary(1, 3) ^ primary(3, 35) ^ secondary(2, 6) ^ tertiary(4, 17)
    assert quotient(target, lower) and (not quotient(target, full))
    print('Odd tame invariants agree at p^4 and p^5 with different radical choices:', result)
    print('Middle boundary is nonzero before optimizing, and killed by extreme m0*chi_2.')
    print('dim J4 = 15; log2 |H^1(G,T/16)| = 74.')
