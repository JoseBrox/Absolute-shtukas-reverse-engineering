"""Integer controls for the same-chart composition of three left apertures."""

from itertools import combinations, product
from math import lcm

from sympy import Matrix, diag, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form


def valuation(n, p):
    n = abs(n)
    exponent = 0
    while n % p == 0:
        exponent += 1
        n //= p
    return exponent


def verify(d1, d2, a_seed):
    # Physical order P' = A1 | A2 | F, then H0 | D1 | D2 | Q2.
    a1 = list(range(d1))
    a2 = list(range(d1, d1 + d2))
    f = d1 + d2
    h0 = f + 1
    p0 = h0 + 1
    first = list(range(p0, p0 + d1))
    second = list(range(p0 + d1, p0 + d1 + d2))
    bottom = second[-1] + 1
    n = bottom + 1
    coeff_eye = eye(n)
    e = [coeff_eye[:, j] for j in range(n)]
    a = Matrix(d1, d2, lambda i, j: a_seed * (i + 1) - (j + 1))
    # Two distinct primitive projected earlier pieces; allow off-diagonal
    # mixing within P' instead of making them visibly coordinate at entry.
    mix = eye(n)
    mix[0, a2[0]] = 3
    mix[f, a1[0]] = -1
    assert mix.det() == 1
    k1 = [mix[:, j] + (j + 2) * e[h0] for j in a1]
    k2 = [mix[:, j] - (j + 1) * e[h0] for j in a2]
    e1 = [e[first[j]] + k1[j] for j in range(d1)]
    d1_part = [sum((int(a[i, j]) * e[first[i]] for i in range(d1)), zeros(n, 1))
               for j in range(d2)]
    e2 = [e[second[j]] + d1_part[j] + k2[j] for j in range(d2)]
    g2 = 4 * e[0] - 3 * e[h0] + 7 * e[first[0]] - 2 * e[second[-1]]
    r2 = e[bottom] + g2
    r1 = r2 + 2 * e[second[-1]]
    r0 = r1 - 7 * e[first[0]]

    def assert_additive_complement(p_indices, columns):
        mat = Matrix.hstack(*(e[j] for j in p_indices), *columns)
        assert abs(mat.det()) == 1

    assert_additive_complement(range(p0), e1 + e2 + [e[bottom]])
    assert_additive_complement(range(p0 + d1), e2 + [e[bottom]])
    assert_additive_complement(range(bottom), [e[bottom]])
    assert_additive_complement(range(p0), [e[j] for j in first + second] + [r0])
    assert_additive_complement(range(p0 + d1), [e[j] for j in second] + [r1])
    assert_additive_complement(range(bottom), [r2])
    # Literal R-graph on a middle leaf is d2 + A d2 over the earlier Q0.
    for j in range(d2):
        assert (e2[j] - e[second[j]] - d1_part[j]) == k2[j]
    assert r0 == r2 - sum((g2[j] * e[j] for j in first + second), zeros(n, 1))
    for i, j in product(range(d1), range(d2)):
        outer_leaf = e1[i] + e2[j] - sum((a[u, j] * e1[u] for u in range(d1)), zeros(n, 1))
        assert all(outer_leaf[t] == int(t in (first[i], second[j])) for t in range(p0, n))

    def pair(x, y):
        return Matrix.vstack(x, y)

    def chart(vector):
        x, y = vector[:n, 0], vector[n:, 0]
        # One original last graph shear, then the fixed P' section basis.
        corr = x[bottom] * g2
        x, y = mix.inv() * (x - corr), mix.inv() * (y - corr)
        z1 = Matrix([y[j] for j in a1])
        z2 = Matrix([y[j] for j in a2])
        b1 = Matrix([y[j] - x[j] for j in first])
        b2 = Matrix([y[j] - x[j] for j in second])
        # Store independent adjacent-composition syndromes z_i, z_i-b_i'.
        dif1, dif2 = z1 - (b1 - a * b2), z2 - b2
        for i, j in enumerate(first):
            y[j] = dif1[i]
        for i, j in enumerate(second):
            y[j] = dif2[i]
        return pair(x, y)

    ident = eye(2 * n)
    shear = Matrix.hstack(*(chart(ident[:, j]) for j in range(2 * n)))
    assert abs(shear.det()) == 1
    zero = zeros(n, 1)

    def literal_source(level, q):
        prefix = list(range(p0 + (d1 if level >= 1 else 0) + (d2 if level == 2 else 0)))
        q_band = (e1 if level == 0 else []) + (e2 if level <= 1 else []) + [e[bottom]]
        r_v = [e[j] for j in [h0] + first + second] + [r2]
        return Matrix.hstack(*(
            [pair(e[j], zero) for j in prefix] + [pair(zero, v) for v in q_band]
            + [pair(v, v) for v in r_v] + [pair(e[j], q * e[j]) for j in range(f + 1)]
        ))

    def scales(level, q):
        coordinates = (first + second if level == 0 else a1 + second if level == 1 else a1 + a2)
        return [abs(q) if j in [n + i for i in coordinates + [f]] else 1 for j in range(2 * n)]

    instances = [(2, 2, 7), (2, 7, 7), (2, 14, 7), (14, 14, 14), (28, 98, 8), (1, -8, 49)]
    checks = 0
    for qs in instances:
        lattices = [scales(i, q) for i, q in enumerate(qs)]
        for i in range(3):
            assert hermite_normal_form(shear * literal_source(i, qs[i])) == diag(*lattices[i])
        ends = [lcm(u, w) for u, w in zip(lattices[0], lattices[2])]
        all_three = [lcm(*x) for x in zip(*lattices)]
        for p, h in product((2, 3, 5, 7), range(1, 7)):
            v0, v1, v2 = [valuation(q, p) for q in qs]
            clip = lambda a: min(h, a)
            b = max(v0, v1, v2)
            expected = (f + 1) * clip(b) + d1 * clip(min(v0, max(v1, v2))) + d2 * clip(min(max(v0, v1), v2))
            assert sum(clip(valuation(z, p)) for z in all_three) == expected
            relative = d1 * clip(max(0, v1 - v2)) + d2 * clip(max(0, v1 - v0)) + clip(max(0, v1 - max(v0, v2)))
            assert sum(clip(valuation(u // w, p)) for u, w in zip(all_three, ends)) == relative
            ambient = (d1 * (clip(max(v1, v2)) - clip(v2)) + d2 * (clip(max(v0, v1)) - clip(v0))
                       + clip(b) - clip(max(v0, v2)))
            assert sum(clip(valuation(u, p)) - clip(valuation(w, p)) for u, w in zip(all_three, ends)) == ambient
            checks += 1

    # Two genuine witnesses in the fixed ambient endpoint image, but not
    # in the chosen intermediate raw image. Test explicit original lifts.
    for q_mid, p, bound in [(2, 2, a1[0]), (7, 7, second[0])]:
        direct = zeros(2 * n, 1)
        direct[n + bound] = 7 if p == 2 else 2
        witness = shear.inv() * direct
        assert all(z.q == 1 for z in literal_source(0, 2).inv() * witness)
        assert all(z.q == 1 for z in literal_source(2, 7).inv() * witness)
        assert any(z.q != 1 for z in literal_source(1, q_mid).inv() * witness)
        assert any(int(z) % p for z, k in zip(direct, scales(1, q_mid)) if k % p == 0)
    print(f"D1={d1}, D2={d2}, A seed {a_seed}: {3*len(instances)} literal HNF matches, {checks} cap checks, both explicit residue witnesses pass")


if __name__ == '__main__':
    for sizes in ((1, 1, 3), (1, 2, -2), (2, 1, 7)):
        verify(*sizes)
