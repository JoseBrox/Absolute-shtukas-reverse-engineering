"""Dyadic depth-two orders. Python 3, standard library only.

Run python check_dyadic.py. Orders are tested on the certified A146
generators via A132. Each modular system returns a checked primal witness
or an independently checked dual obstruction. Source for the inputs:
https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/93a85bf2e9cc55660a4c3547413d4fd0afeec2c3
"""
from math import comb


def valuation(x, cap):
    return min((x & -x).bit_length() - 1, cap) if x else cap


def unit_log(x, bits):
    # Recover the 5-exponent of any 1 mod 4 unit one bit at a time.
    result = 0
    for bit in range(bits):
        modulus = 1 << (bit + 3)
        if pow(5, result, modulus) != x % modulus:
            result += 1 << bit
        assert pow(5, result, modulus) == x % modulus
    return result


def scalar(v, bits, d=2):
    assert v % (1 << valuation(d, d)) == 0
    mod = 1 << bits
    t = (1 << d) * pow(5, v, 4 * mod)
    return (2 * sum(unit_log(1 + pow(t, l, 4 * mod), bits)
                    for l in range(2, bits + 3, 2)) - ((v >> valuation(d, d)) * pow(d >> valuation(d, d), -1, mod))) % mod


def fixed_point(bits):
    modulus = 1 << bits
    v = 0
    for _ in range(bits + 1):
        nv = (2 * scalar(v, bits) + v) % modulus
        if nv == v:
            return v
        v = nv
    raise AssertionError("iteration did not stabilize")


def cocycles(k, v, sign, d=2):
    n = valuation(k, k)
    precision = n + 1
    mod = 1 << precision
    t = (-1 if sign else 1) * (1 << d) * pow(5, v, 4 * mod)
    x = [0] * (k + 1)
    z = [0] * (k + 1)
    for l in range(1, precision + 2, 2):
        plus = unit_log(1 - pow(t, l, 4 * mod), precision)
        minus = unit_log(1 + pow(t, l, 4 * mod), precision)
        x[0] += plus * pow(l, k, mod)
        for j in range(k + 1):
            x[j] -= minus * comb(k, j) * pow(l, k - j, mod)
    for l in range(2, precision + 2, 2):
        minus = unit_log(1 + pow(t, l, 4 * mod), precision)
        for j in range(k + 1):
            z[j] += 2 * minus * comb(k, j) * pow(l, k - j, mod)
    # gamma=(5,1,0) is diagonal in the integral basis (e0-(d/2+sign)e1,e1).
    torsion = 2 + (k + 1).bit_length() - 1
    mm = 1 << (precision + torsion)
    rows, xs, zs, etas = [], [], [], []
    for chi, c2, c5 in [(-1,0,0), (5,1,0), (1,2,0), (1,0,1)]:
        ct = d * c2 + v * c5 + sign * ((chi - 1) // 2)
        for i in range(k + 1):
            rows.append([((comb(k-j, i-j) * pow(2*ct, i-j, mm) * pow(chi, j+1, mm)
                           if i >= j else 0) - (i == j)) % mm for j in range(k+1)])
            xs.append(c5 * x[i] % mod)
            zs.append((c5 * z[i] + (c2 if i == k else 0)) % mod)
            etas.append(ct % 2 if i == 0 else 0)
    return torsion, rows, xs, zs, etas


def certify(a, b, exponent):
    # Row elimination in Z/2^exponent. Column swaps only.
    # Cleared entries below each pivot, then back substitution.
    modulus = 1 << exponent
    mask = modulus - 1
    m, n = len(a), len(a[0])
    rows = [[x & mask for x in row] for row in a]
    rhs = [x & mask for x in b]
    ids = list(range(n))
    history = []
    rank = 0
    while rank < min(m, n):
        piv = min(((valuation(rows[i][j], exponent), i, j)
                   for i in range(rank, m) for j in range(rank, n)),
                  default=(exponent, rank, rank))
        degree, ii, jj = piv
        if degree == exponent:
            break
        r = rank
        rows[ii], rows[r] = rows[r], rows[ii]
        rhs[ii], rhs[r] = rhs[r], rhs[ii]
        if jj != r:
            for row in rows:
                row[r], row[jj] = row[jj], row[r]
            ids[r], ids[jj] = ids[jj], ids[r]
        scale = pow(rows[r][r] >> degree, -1, modulus)
        rows[r] = [x * scale & mask for x in rows[r]]
        rhs[r] = rhs[r] * scale & mask
        terms = []
        for i in range(r + 1, m):
            multiplier = rows[i][r] >> degree
            if multiplier:
                rows[i] = [(x - multiplier * y) & mask for x, y in zip(rows[i], rows[r])]
                rhs[i] = (rhs[i] - multiplier * rhs[r]) & mask
                terms.append((i, multiplier))
        history.append((r, ii, scale, terms))
        rank += 1

    def obstruction(i, scale):
        # Pull a dual row through the transpose of all row operations.
        y = [0] * m
        y[i] = scale
        for r, ii, factor, terms in reversed(history):
            y[r] = (y[r] - sum(mult * y[h] for h, mult in terms)) * factor & mask
            y[ii], y[r] = y[r], y[ii]
        assert all(sum(yy * row[j] for yy, row in zip(y, a)) & mask == 0 for j in range(n))
        assert sum(yy * t for yy, t in zip(y, b)) & mask
        return False

    for i in range(m):
        pivot = rows[i][i] if i < rank else modulus
        if rhs[i] % pivot:
            return obstruction(i, modulus // pivot)
    u = [0] * n
    for i in reversed(range(rank)):
        rem = (rhs[i] - sum(z * w for z, w in zip(rows[i][i+1:], u[i+1:]))) & mask
        assert rem % rows[i][i] == 0
        u[i] = rem // rows[i][i]
    solution = [0] * n
    for j, col in enumerate(ids):
        solution[col] = u[j]
    assert all((sum(z * w for z, w in zip(row, solution)) - t) & mask == 0
               for row, t in zip(a, b))
    return True


def check_case(k, v, sign):
    c, rows, xs, zs, etas = cocycles(k, v, sign)
    n = valuation(k, k)
    def test(b, z, quotient=False):
        a = [row + [x << c] for row, x in zip(rows, xs)] if quotient else rows
        return certify(a, [x << c for x in z], b + c)
    assert not test(1, xs)
    assert test(1, etas)
    height = valuation(scalar(v, n + 2), n + 2)
    extra = int(k & (k - 1) == 0)
    expected = [min(n, height), min(n, height + extra)]
    for i, quotient in enumerate([False, True]):
        for b in range(1, n + 2):
            assert test(b, zs, quotient) == (b <= expected[i]), (k, v, sign, b, i)
    return 2 + 2 * (n + 1)


if __name__ == "__main__":
    root = fixed_point(64)
    assert valuation(root, 64) == 4
    for v in range(0, 1024, 2):
        assert valuation(scalar(v, 62), 62) == valuation((v-root)//2, 62)
    print("v_star mod 2^64 =", root, flush=True)
    total = cases = 0
    for k in (4, 8, 12, 16, 20, 24, 28, 32, 48, 64):
        vs = (0, 2, 4, 6, 8, 16, 32, root % 256) if k <= 32 else (0, 4, 16)
        for v in dict.fromkeys(vs):
            for sign in (0, 1):
                total += check_case(k, v, sign)
                cases += 1
        print("checked k =", k, flush=True)
    print(cases, "chart inputs,", total, "witness or obstruction checks, 512 scalar checks")

    extra_count = 0
    for d in (4, 6, 8, 10, 12, 16, 24):
        a = valuation(d, d)
        for k in (4, 8, 12, 16):
            n = valuation(k, k)
            for v in (0,1,2,4,8,2**(a+1),2**(a+2)):
                for sign in (0,1):
                    c, rows, _, zs, _ = cocycles(k, v, sign, d)
                    if v and valuation(v,v) <= a:
                        order, highest = 0, 1
                    elif a <= n:
                        order = min(n+1-a, valuation(scalar(v,n+2,d),n+2))
                        highest = order+1
                    else:
                        assert not certify(rows, [x << c for x in zs], 1+c)
                        extra_count += 1
                        continue
                    for b in range(1, highest+1):
                        assert certify(rows, [x << c for x in zs], b+c) == (b<=order), (d,k,v,sign,b,order)
                        extra_count += 1
    print(extra_count, "additional certificate checks for the single class at even depths 4 through 24")
