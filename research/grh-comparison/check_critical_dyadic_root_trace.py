"""Finite exact checks for CB82. Run in a checkout with the A32 Git pin."""
import argparse
from fractions import Fraction
from math import comb
from pathlib import Path

from check_dyadic_weight_thresholds import pinned_solver


def check_canonical_pair(level, unit, bits):
    """Work in (Z/2^bits)[s]/(s^(2^level)-unit), including nonsplit fibers."""
    degree = 1 << level
    modulus = 1 << bits
    one = [1] + [0]*(degree - 1)
    times_s = [0, 1] + [0]*(degree - 2)

    def multiply(left, right):
        result = [0]*degree
        for i, a in enumerate(left):
            for j, b in enumerate(right):
                power = i+j
                result[power % degree] += a*b*(unit if power >= degree else 1)
        return [v % modulus for v in result]

    def sqrt_one_minus_four(z):
        # sqrt(1-4z) = 1 - 2*sum_{i>=1} Catalan(i-1)*z^i.
        # All of our z have z^degree divisible by two.
        power = one
        result = one.copy()
        for i in range(1, degree*bits+1):
            power = multiply(power, z)
            catalan = comb(2*(i-1), i-1)//i
            result = [(a - 2*catalan*b) % modulus for a, b in zip(result, power)]
        assert not any(power)
        expected = [(a - 4*b) % modulus for a, b in zip(one, z)]
        assert multiply(result, result) == expected
        return result

    inv5 = pow(5, -1, modulus)
    plus, minus = [sqrt_one_minus_four([(a + sign*b)*inv5 % modulus
                                         for a, b in zip(one, times_s)]) for sign in (-1, 1)]
    normative = sqrt_one_minus_four([4*x for x in multiply(times_s, times_s)])
    assert [5*x % modulus for x in multiply(plus, minus)] == normative




def critical_series(limit):
    """Coefficients of F_0(z), F_1(z), (1-16z)^(1/4)."""
    f0, f1, fourth = [Fraction(1)], [Fraction(1)], [Fraction(1)]
    even, root = Fraction(1), Fraction(1)
    for r in range(1, limit+1):
        even *= 16*(Fraction(1, 2)-(2*r-2))*(Fraction(1, 2)-(2*r-1))/((2*r-1)*(2*r))
        root *= -16*(Fraction(1, 4)-(r-1))/r
        catalan = comb(2*(r-1), r-1)//r
        f0.append(-Fraction(catalan))
        f1.append((even+root)/2)
        fourth.append(root)
        assert f1[-1].denominator % 2 == 1
    return f0, f1, fourth


def square_series(series):
    return [sum(series[j]*series[r-j] for j in range(r+1)) for r in range(len(series))]


def determinant(matrix):
    """Fraction-free elimination, with row swaps."""
    rows = [r.copy() for r in matrix]
    sign, previous = 1, 1
    for i in range(len(rows)-1):
        pivot_row = next(j for j in range(i,len(rows)) if rows[j][i])
        if i != pivot_row:
            rows[i], rows[pivot_row] = rows[pivot_row], rows[i]
            sign *= -1
        pivot = rows[i][i]
        for j in range(i+1, len(rows)):
            for k in range(i+1, len(rows)):
                value = rows[j][k]*pivot - rows[j][i]*rows[i][k]
                assert value % previous == 0
                rows[j][k] = value//previous
        previous = pivot
    return sign*rows[-1][-1]


def rational_norm(series, degree, W):
    # z^degree=W, v_2(W)>=2. Mod 8, terms of index >=2*degree vanish.
    modulus = 8
    residues = [c.numerator*pow(c.denominator, -1, modulus) % modulus
                for c in series[:2*degree]]
    columns = []
    for j in range(degree):
        column = [0]*degree
        for r, value in enumerate(residues):
            q, pos = divmod(r+j, degree)
            column[pos] += value*W**q
        columns.append([x % modulus for x in column])
    return determinant(columns) % modulus


def check_paired_norms():
    degree_limit = 32
    f0, f1, fourth = critical_series(degree_limit)
    # s+s'=4F_1-2b, b=(1-16z)^(1/4). Verify (s+s')²=2+2b².
    b2 = square_series(fourth)
    target = [2*v for v in b2]
    target[0] += 2
    assert square_series([4*f-2*b for f,b in zip(f1,fourth)]) == target
    assert square_series(b2) == [1, -16]+[0]*(degree_limit-1)
    count = 0
    for h in (2, 3, 4, 5):
        for W in range(-48,49,4):
            expected = (1 + W) % 8
            assert rational_norm(f0, 1 << (h-1), W) == expected
            assert rational_norm(f1, 1 << (h-2), W) == expected
            count += 2
    return count


def defect(k, parity, height):
    half = 1 << (height-1)
    return [comb(k, i)*sum((parity+2*(j+half))**i - (parity+2*j)**i
                           for j in range(half)) for i in range(k+1)]


def check_trace_cancellation(api):
    count = 0
    for height in range(1, 6):
        for k in range(4, 69, 4):
            n = api["valuation"](k, k)
            modulus = 1 << (n+height+1)
            for parity in (0, 1):
                correction = defect(k, parity, height)
                if height > 1:
                    assert all(value % modulus == 0 for value in correction)
                else:
                    # [x^(k-i) y^i] in (x+parity*y)^(k-1)y + (x+parity*y)^(k-2)y².
                    for i, value in enumerate(correction):
                        expected = 0
                        if i >= 1:
                            expected += comb(k-1, i-1)*parity**(i-1)
                        if i >= 2:
                            expected += comb(k-2, i-2)*parity**(i-2)
                        assert value % modulus == (expected % 2)*(modulus//2)
                count += len(correction)
    return count


def chart(api, d, k, v, sign):
    """Original A32 four-group matrices; corrected only on the two signed odd rows."""
    n = api["valuation"](k, k)
    raw_bits = n+(d-1).bit_length()
    assert raw_bits <= 3*d-2  # the later odd rows vanish at this precision
    t = (-1)**sign * (1 << d) * 5**v
    plus, minus = [api["unit_log"](1 + s*t, raw_bits) for s in (-1, 1)]
    shifts = [0]*(k+1)
    if d == 4:
        shifts = [x-y for x, y in zip(defect(k, 0, 1), defect(k, 1, 1))]
    if d == 6:
        shifts = [0 if i <= 2 else -(1 << (raw_bits-1))*comb(k-2, i-2)
                  for i in range(k+1)]
    raw = [(plus*int(i == 0) - minus*comb(k, i) + shifts[i]) % (1 << raw_bits)
           for i in range(k+1)]
    scale = 1 << (d-2)
    assert all(value % scale == 0 for value in raw)
    x = [c5*(value//scale) for c5 in (0, 0, 0, 1) for value in raw]
    denominator, matrix, _, z, _ = api["cocycles"](k, v, sign, d)

    def test(bits, target, *extra_columns):
        assert bits <= n+1
        rows = [r+[column[i] << denominator for column in extra_columns]
                for i, r in enumerate(matrix)]
        return api["certify"](rows, [value << denominator for value in target], bits+denominator)

    return raw_bits-d+2, x, z, test


def check_nondivisible(api, d, k, v, sign, norm_scalar):
    a, n, u = (api["valuation"](x, x) for x in (d, k, v))
    power = int(k & (k-1) == 0)
    assert a in (2, 3) and u < a
    assert n == d-1-u
    # The normalized Z' correction has valuation four, so it vanishes
    # modulo the largest test modulus (16). The reference uses the old basis.
    known, h, z, test = chart(api, d, k, v, sign)
    eta = []
    for chi, c2, c5 in [(-1,0,0), (5,1,0), (1,2,0), (1,0,1)]:
        translation = d*c2 + v*c5 + sign*((chi-1)//2)
        eta.extend([translation] + [0]*(k-1) + [norm_scalar*c2])
    mixed = a-2+power if a == 3 else 0
    assert test(1, h) and not test(2, h)
    assert not test(2, [2*value for value in z], h)
    count = 3

    def scaled_h(bits):
        exponent = min(u, bits-1) if bits > known else 0
        assert known+exponent >= bits
        return [value << exponent for value in h]

    for bits in (2, 3):
        assert test(bits, [2*value for value in eta], scaled_h(bits)) == (bits == 2)
        count += 1
    for level in range(1, a):
        bits = level+2
        target = [4*zi-2*yi for zi, yi in zip(z, eta)]
        assert test(bits, target, scaled_h(bits), [4*yi for yi in eta]) == (level <= mixed)
        count += 1
    return count


def check_depth_six_odd(api, k, v, sign):
    known, h, z, test = chart(api, 6, k, v, sign)
    assert known >= 2 and v % 2 == 1
    eta = []
    for chi, c2, c5 in [(-1,0,0), (5,1,0), (1,2,0), (1,0,1)]:
        ct = 6*c2 + v*c5 + sign*((chi-1)//2)
        eta.extend([ct] + [0]*k)
    assert test(1,h) and not test(2,h)
    assert not test(2,[2*value for value in z],h)
    assert not test(2,[2*value for value in eta],h)
    # The plane is primitive, so its saturated-line test needs only
    # one power of two to clear H_sat. The odd eta multiplier is 1 mod 2.
    assert test(2,[2*(zi-yi) for zi,yi in zip(z,eta)],h) == (k & (k-1) == 0)
    return 5


def check_divisible(api, d, k, v, sign):
    n, a = api["valuation"](k, k), api["valuation"](d, d)
    h = api["valuation"](api["scalar"](v, n+2, d), n+2)
    power = int(k & (k-1) == 0)
    order = min(n+1-a, h+power)
    known, x, z, test = chart(api, d, k, v, sign)
    assert not test(1, x)
    count = 1
    for bits in sorted({order, order+1} - {0}):
        factor = min(h, bits) if bits > known else 0
        assert known+factor >= bits
        assert test(bits, z, [value << factor for value in x]) == (bits <= order)
        count += 1
    return count


def half_nome_from_lambda(lambda_over_16, bits):
    """Invert lambda/16=t V(t) from A81's product by exact bit lifting."""
    modulus = 1 << bits

    def lambda_series(t):
        if t == 0:
            return 0
        depth = (t & -t).bit_length()-1
        product = 1
        for m in range(1, bits//(2*depth)+2):
            numerator = 1 + pow(t, 2*m, modulus)
            denominator = 1 + pow(t, 2*m-1, modulus)
            product = product * numerator * pow(denominator, -1, modulus) % modulus
        return t * pow(product, 8, modulus) % modulus

    t = 0
    for bit in range(1, bits):
        if (lambda_series(t)-lambda_over_16) & (1 << bit):
            t += 1 << bit
    assert lambda_series(t) == lambda_over_16
    return t


def check_power_calibration():
    """Test the actual half-nome at extra digits on coprime odd smooth endpoints."""
    cases = sharp_velocity = theta_corrections = 0
    for D0 in (9, 10, 12, 13):
        base_exponent = 1 << (D0-3)
        a0, c0 = 3**base_exponent, 5**base_exponent
        delta = c0-a0
        assert delta % (1 << (D0+1)) == 1 << D0
        for A in (1, 2, 3):
            M, B = 1 << (A+1), A+3
            G = 1 << (M+B)
            s = ((1 << A) - D0 + 4) % M
            d = D0+s-4
            assert d % M == 1 << A
            # Extra relative digits see the first nonlinear binomial and theta terms.
            relative_bits = max(B, D0+1, d+5)
            unit_modulus = 1 << relative_bits
            initial_unit = (delta >> D0) * pow(c0, -1, unit_modulus) % unit_modulus
            for target_exponent in (0, 1 << (A-1)):
                for sign in (-1, 1):
                    target = sign*pow(5, target_exponent, 1 << B) % (1 << B)
                    odd_class = target * pow(initial_unit, -1, 1 << B) % (1 << B)
                    period = 1 << (s+B)
                    # H=Umax*log(c0); certify h>H-H/log(H) by an integer upper bound for log(H).
                    for upper in (256*G+3, 257*G+17):
                        u = upper - (upper-(odd_class << s)) % period
                        assert u > 0 and 0 <= upper-u < G
                        log_height_bound = (upper*c0.bit_length()).bit_length()
                        assert G*log_height_bound <= upper
                        assert (upper-u)*log_height_bound < upper
                        bits = d+relative_bits
                        modulus = 1 << (bits+4)
                        ratio = a0 * pow(c0, -1, modulus) % modulus
                        lam = (1-pow(ratio, u, modulus)) % modulus
                        assert lam & -lam == 1 << (D0+s)
                        w = u >> s
                        velocity = (lam >> (D0+s)) * pow(w*initial_unit, -1, unit_modulus) % unit_modulus
                        assert (velocity-1) % (1 << (D0-1)) == 0
                        if s > 0:
                            assert (velocity-1) % (1 << D0) == 1 << (D0-1)
                            sharp_velocity += 1
                        t = half_nome_from_lambda(lam >> 4, bits)
                        assert t & -t == 1 << d
                        assert (t >> d) % (1 << B) == target
                        theta_corrections += t != lam >> 4
                        signed_unit = sign*(t >> d) % (1 << B)
                        exponent = next(e for e in range(1 << (B-2))
                                        if pow(5, e, 1 << B) == signed_unit)
                        assert exponent == target_exponent
                        cases += 1
    assert sharp_velocity > 0 and theta_corrections == cases
    return cases, sharp_velocity, theta_corrections


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a32", type=Path, help="optional exact pinned A32 source")
    api = pinned_solver(parser.parse_args().a32)
    pairs = [(height, unit, bits) for height in (1, 2, 3) for unit in (-125, -5, -1, 1, 5, 25)
             for bits in (5, 9)]
    for case in pairs:
        check_canonical_pair(*case)
    print(f"{len(pairs)} exact paired square-root identities in finite root algebras.")
    print(f"{check_paired_norms()} exact first- and second-stage determinant norms.")
    print(f"{check_trace_cancellation(api)} critical trace-difference coefficients.")
    calibrated, sharp, nonlinear = check_power_calibration()
    print(f"{calibrated} exact powered endpoint and height tests; {sharp} sharp binomial "
          f"error valuations; {nonlinear} nonzero half-nome corrections at extra digits.")
    cases = [(4, k, v, sign, 2) for k, v in ((4,2), (12,2), (8,1), (24,1))
             for sign in (0,1)]
    cases.extend([(8,32,4,0,2), (8,96,12,1,6), (8,64,2,1,6)])
    total = sum(check_nondivisible(api, *case) for case in cases)
    div_cases = [(4,4,v,sign) for v in (0,4,8) for sign in (0,1)]
    div_cases.extend([(6,8,6,1), (6,24,12,0), (8,32,8,1), (8,48,8,0), (8,16,0,1)])
    total += sum(check_divisible(api, *case) for case in div_cases)
    six_cases = [(k, v, sign) for k in (8, 24) for v, sign in ((1,0),(3,1))]
    total += sum(check_depth_six_odd(api, *case) for case in six_cases)
    print(f"{len(cases)+len(div_cases)+len(six_cases)} parameter inputs; {total} original-monomial "
          "rational-cohomology certificates.")


if __name__ == "__main__":
    main()
