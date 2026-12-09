"""Finite checks for the two CB78 propositions, using standard Python only."""
import argparse
from hashlib import sha256
from itertools import combinations
from math import comb, gcd, prod
from pathlib import Path
import subprocess


A32 = "c79e72d0aa6e0c1473897feede7d03ab0b49c654"
SOURCE = "computations/A32/check_dyadic.py"
DIGEST = "7a6ab5959c4355a95d0c1af56ebc3127769143d2fd8198c20a7d0b5c615799fb"


def pinned_solver(filename):
    if filename is None:
        repository = Path(__file__).resolve().parents[2]
        source = subprocess.check_output(
            ["git", "-C", str(repository), "show", f"{A32}:{SOURCE}"]
        )
    else:
        source = filename.read_bytes()
    if sha256(source).hexdigest() != DIGEST:
        raise ValueError(f"Expected {SOURCE} from A32 at {A32}")
    module = {"__name__": "pinned_a32"}
    exec(compile(source, SOURCE, "exec"), module)
    return module


def chart(api, d, k, v, sign):
    denom, matrix, x, z, _ = api["cocycles"](k, v, sign, d)
    scale = 1 << (d - 2)
    assert all(value % scale == 0 for value in x)

    def test(bits, target, *extra_columns):
        rows = [row + [column[i] << denom for column in extra_columns]
                for i, row in enumerate(matrix)]
        return api["certify"](rows, [value << denom for value in target], bits + denom)

    return [value // scale for value in x], z, test


def nondivisible(api, d, k, v, sign, norm_scalar):
    val = api["valuation"]
    n, a, u = val(k, k), val(d, d), val(v, v)
    assert d == 4 and a == 2 and u < a and n == d - u
    assert val(norm_scalar, 10) == 1
    x, z, test = chart(api, d, k, v, sign)
    # The correction R_* has valuation four, and the maximum test modulus
    # here is eight. Thus x represents the required divided relation.
    known = n - d + 3
    eta = []
    for chi, c2, c5 in [(-1, 0, 0), (5, 1, 0), (1, 2, 0), (1, 0, 1)]:
        translation = d*c2 + v*c5 + sign*((chi - 1)//2)
        eta.extend([translation] + [0]*(k - 1) + [norm_scalar*c2])
    power_of_two = int(k & (k - 1) == 0)
    plane = 1 + int(a == 2 and power_of_two)
    mixed = 0 if a == 2 else a - 2 + power_of_two

    def scaled_relation(bits):
        # Only restrict the multiplier when the raw moment precision
        # is insufficient, using the proved bound from the top row.
        power = min(u, bits - 1) if bits > known else 0
        assert power + known >= bits
        return [value << power for value in x]

    assert test(1, x) and not test(2, x)
    assert not test(2, [2*value for value in z], x)
    checks = 3
    for bits in (2, 3):
        assert test(bits, [2*value for value in eta], scaled_relation(bits)) == (bits - 1 <= plane)
        checks += 1
    if plane == 1:
        for t in range(1, a):
            bits = t + 2
            # Write the required odd multiplier as 1 + 2l.
            target = [4*zi - 2*yi for zi, yi in zip(z, eta)]
            assert test(bits, target, scaled_relation(bits), [4*yi for yi in eta]) == (t <= mixed)
            checks += 1
    return checks



def depth_twelve(api):
    """Test the extended positive norm and weighted witness at the new boundary."""
    d = 12
    witnesses = obstructions = 0
    for u in (0, 1):
        known = 3 - u
        dprime = d >> u
        for odd_part in (1, 3):
            k = odd_part << (d - u - 2)  # g(12) = 2.
            for sign, unit in ((0, 1), (1, 3)):
                raw_bits = d - 2 + known
                t = (-1)**sign * (1 << d) * pow(5, unit << u, 1 << (raw_bits + 2))
                weights = [api["unit_log"](1 + s*t, raw_bits) >> (d-2) for s in (-1, 1)]
                h, poly, choose = {}, {}, 1
                for i in range(k + 1):
                    left, right = pow(sign, i, 8), pow(sign + 1, i, 8)
                    hi = choose * (weights[0]*left - weights[1]*right) * pow(unit, -1, 8)
                    if hi % (1 << known):
                        h[i] = hi % (1 << known)
                    if choose * left % 8:
                        poly[i] = choose * left % 8
                    choose = choose*(k-i)//(i+1)
                assert h[0] % 4 == 2 and h[k] % 2 == 1
                for J in (4, 8):
                    # R_* vanishes modulo eight and 2K is four modulo eight.
                    A, C = 2 << u, 4
                    found = False
                    for m in range(J):
                        common = min(J, (1 << known)*gcd(m, J))
                        if (A - m*h[0]) % common:
                            continue
                        assert common == J
                        if any((C*(i == k) + dprime*m*hi) % J for i, hi in h.items() if i%2 == 0):
                            continue
                        remainder = {i: (A*poly.get(i, 0) - m*h.get(i, 0)) % J
                                     for i in poly.keys() | h.keys()}
                        den = 2 << u
                        modulus = den*J
                        numerator = {i-1: ri*pow(k-i+1, -1, modulus) % modulus
                                     for i, ri in remainder.items() if ri}
                        for chi, c2, c in ((-1,0,0), (5,1,0), (1,2,0), (1,0,1)):
                            image = {i: -yi for i, yi in numerator.items()}
                            for i, yi in numerator.items():
                                # i is the e_1 degree and i+1 the cyclotomic exponent.
                                for step in range(1+min(k-i, modulus.bit_length()) if c else 1):
                                    term = yi*pow(chi, i+1, modulus)*comb(k-i, step)*(den*c)**step
                                    image[i+step] = image.get(i+step, 0) + term
                            for i in image.keys() | h.keys() | poly.keys() | {k}:
                                target = C*c2*(i == k) + A*c*poly.get(i, 0) - m*(c-dprime*c2)*h.get(i, 0)
                                assert (image.get(i, 0) - den*target) % modulus == 0
                        found = True
                        break
                    assert found == (J == 4 or odd_part == 1)
                    witnesses += found
                    obstructions += not found
    return witnesses, obstructions

def sieve():
    # Finite combinatorial checks of the pointwise block truncations, CRT
    # endpoint errors, and union over the two additional deep residues.
    blocks = ((23, 29, 31, 37, 41), (11, 13, 17, 19), (3,))
    primes = tuple(p for block in blocks for p in block)
    m = prod(primes)
    step, start, length = 50, 201, 321
    interval = range(-11, -11 + length)
    values = {t: start + step*t for t in interval}
    pointwise = intervals = tails = 0
    for initial in (0, 1):
        for value in values.values():
            upper, errors = [], []
            for i, block in enumerate(blocks):
                hits = sum(value % p == 0 for p in block)
                degree = 2*(initial + i)
                upper.append(sum((-1)**j*comb(hits, j) for j in range(degree + 1)))
                errors.append(comb(hits, degree + 1))
            top = prod(upper)
            bottom = top - sum(e*prod(upper[:i] + upper[i+1:]) for i, e in enumerate(errors))
            assert bottom <= int(gcd(m, value) == 1) <= top
            pointwise += 1
    # All squarefree divisor terms on the same interval. The error for
    # each term in one prescribed auxiliary residue is strictly below one.
    for size in range(len(primes) + 1):
        for subset in combinations(primes, size):
            e = prod(subset)
            for modulus, residue in ((1, 0), (47, 4), (49, 18), (43**2, 172)):
                count = sum(value % e == 0 and t % modulus == residue
                            for t, value in values.items())
                assert abs(count*modulus*e - length) < modulus*e
                intervals += 1
    genuine_hits = 0
    for depth in (2, 3, 4):
        # Shift the same progression far enough for positive coordinates.
        candidates = [m + start + step*t for t in range(length)]
        primitive = [b for b in candidates if gcd(b, m) == 1]
        bad = set()
        union_bound = 0
        for p in (7, 43, 47, 53, 59):
            prime_power = p**depth
            inverse = pow(step, -1, prime_power)
            for shift in (0, m):
                residue = -(m + start + shift)*inverse % prime_power
                actual = {b for b in primitive if (b + shift) % prime_power == 0}
                by_crt = {b for b in primitive
                          if ((b - m - start)//step) % prime_power == residue}
                assert actual == by_crt
                union_bound += len(actual)
                bad |= actual
                tails += 1
        assert len(bad) <= union_bound
        genuine_hits += len(bad)
    assert genuine_hits > 0
    return pointwise, intervals, tails


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a32", type=Path, help="optional copy of the exact pinned A32 script")
    api = pinned_solver(parser.parse_args().a32)
    nondivisible_cases = [(4, k, v, sign, scalar)
                          for k, v in ((8, 2), (24, 2), (16, 1), (48, 1))
                          for sign, scalar in ((0, 2), (1, 6))]
    print("Nondivisible boundaries:", len(nondivisible_cases), "inputs,",
          sum(nondivisible(api, *case) for case in nondivisible_cases), "certificates.", flush=True)
    witnesses, obstructions = depth_twelve(api)
    print(f"Depth twelve: {witnesses} direct translation/diagonal witnesses, "
          f"{obstructions} exhaustive even-row obstructions.")
    points, intervals, tails = sieve()
    print(f"Sieve: {points} pointwise inequalities, {intervals} CRT interval checks, "
          f"{tails} additional prime-power residue checks.")


if __name__ == "__main__":
    main()
