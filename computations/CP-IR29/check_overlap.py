"""Exact checks for IR29. No simultaneous irregularities are assumed."""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CP-IR28"))
from check_window import ds, ev, matrix, mod, nodes, primes, support, val, w

profile = (F(1), F(1), F(9, 10), F(3, 4), F(2, 3))


def constants():
    n = sum(profile)
    a = sum(c * c / 2 for c in profile)
    unit = sum(2 * i * (c + c * c / 2) for i, c in enumerate(profile, 1))
    singular = sum(max(F(0), (d - 1) * c - 1) ** 2 / (d - 1)
                   for i, c in enumerate(profile, 1) for d in ds[:i])
    # d - 1 is integral for the first four terms. Ratios in the two
    # area computations must also use rational arithmetic throughout.
    t = sum((F(d) - 2) ** 2 / (2 * (d - 1)) for d in ds)
    small = sum(h * (F(d) - 2) ** 2 / (2 * d)
                for h, d in zip((1, 0, -1, 1, -1), ds))
    assert n == F(259, 60) and a == F(13741, 7200)
    assert unit + singular == F(19099, 360)
    assert t == F(149, 40) and small == F(19, 20)
    gain = n**2 / (2 * w) - n - a + 2 * w - t - F(1, 4) + small
    delta = gain - unit - singular
    assert delta == F(2357, 21600)
    assert delta * w / n**2 == F(2357, 2683240)
    print("excess", delta, "density", delta * w / n**2)


def rank(rows, p):
    echelon = {}
    for row in rows:
        row = [v % p for v in row]
        for j, v in enumerate(row):
            if not v:
                continue
            if j in echelon:
                row[:] = [(a - v * b) % p for a, b in zip(row, echelon[j])]
            else:
                scale = pow(v, -1, p)
                echelon[j] = [a * scale % p for a in row]
                break
    return len(echelon)


def check():
    iso = cross = tested = hits = 0
    for m in (3, 6, 8, 11, 12):
        all_idx, all_cc, all_mat = matrix(m, 5)
        ids = [i for i, (a, r) in enumerate(all_idx) if a <= m * profile[r - 1]]
        idx = [all_idx[i] for i in ids]
        for p in primes(6 * m + 11):
            if p <= max(11, m):
                continue
            tested += 1
            u = min(m, p - m - 1)
            sp = support(p)
            hits += sum(t <= u for t in sp)
            moments = [sum(h * pow(t, -i, p) for t, h in sp.items()) % p
                       for i in range(11)]
            mult = [1 if a <= u else p**r for a, r in idx]
            h = [[all_mat[i][j] * v * z for j, z in zip(ids, mult)]
                 for i, v in zip(ids, mult)]
            for a in range(1, u + 1):
                singular = [(z, c) for z, c in nodes(a) if val(z, p) == 1]
                assert sorted(singular) == sorted((F(p, d), -c)
                                                  for d, c in zip(ds, (1, -3, 2, 3, -3))
                                                  if p < d * a)
                for z, c in singular:
                    left = [v * ev(b, r, z-a, 1) for v, (b, r) in zip(mult, idx)]
                    right = [v * ev(b, r, z-a, -1) for v, (b, r) in zip(mult, idx)]
                    for row, x in zip(h, left):
                        for j, y in enumerate(right):
                            row[j] -= c * x * y
            assert all(x.denominator % p for row in h for x in row)
            out = []
            remaining = [(t, c) for t, c in sp.items() if t > u]
            for i, (a, r) in enumerate(idx):
                if a > u:
                    continue
                new = []
                for j, (b, l) in enumerate(idx):
                    if b <= u:
                        cc = all_cc[ids[i]][ids[j]]
                        body = sum(co * (1 - (-1)**k) * moments[k] for (_, k), co in cc.items())
                        x = mod(h[i][j] + body, p)
                        expected = sum(c * mod(ev(a, r, t, 1), p) * mod(ev(b, l, t, -1), p)
                                       for t, c in remaining)
                        iso += 1
                    else:
                        x = mod(h[i][j], p)
                        lead = sum(c * (p / z)**l for z, c in nodes(b) if val(z, p) == 1)
                        expected = mod(ev(a, r, -b, 1) * lead, p)
                        cross += 1
                    assert (expected - x) % p == 0, (m, p, a, r, b, l)
                    new.append(x)
                out.append(new)
            limit = (2 * m - p + 1) // 2 if p < 2 * m else len(remaining)
            assert rank(out, p) <= limit
    print(dict(prime_matrix_pairs=tested, isolated_entries=iso, mixed_entries=cross,
               poles_in_support=hits))


if __name__ == "__main__":
    constants()
    check()
