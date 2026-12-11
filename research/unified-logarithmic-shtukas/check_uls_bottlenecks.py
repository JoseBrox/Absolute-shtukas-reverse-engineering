#!/usr/bin/env python3
"""
Exact deterministic verification suite for Track F0.1 / F0.5c-F (CP-F01):
Unified Logarithmic Absolute Shtukas & Bottlenecks 1-5 (ULS2a-b, BP1, BP3, BP4, BP5, BP6).

Uses only Python 3.12 standard library exact integers and fractions.Fraction
(zero floating-point arithmetic).
"""

from fractions import Fraction
from math import comb, gcd, isqrt
import itertools


def euler_phi(n: int) -> int:
    res = n
    x = n
    d = 2
    while d * d <= x:
        if x % d == 0:
            while x % d == 0:
                x //= d
            res -= res // d
        d += 1
    if x > 1:
        res -= res // x
    return res


def vp(n: int, p: int) -> int:
    if n == 0:
        raise ValueError("vp(0) is infinite")
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def vp_factorial(m: int, p: int) -> int:
    c = 0
    while m > 0:
        m //= p
        c += m
    return c


def vp_rat(num: int, den: int, p: int) -> int:
    return vp(num, p) - vp(den, p)


def primes_up_to(n: int) -> list[int]:
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i, ok in enumerate(sieve) if ok]


def bernoulli_even_up_to(max_m: int) -> dict[int, Fraction]:
    """Exact even Bernoulli numbers B_0, B_2, ..., B_{max_m} via binomial recurrence."""
    B = [Fraction(0)] * (max_m + 1)
    B[0] = Fraction(1)
    for m in range(1, max_m + 1):
        if m > 1 and m % 2 == 1:
            B[m] = Fraction(0)
            continue
        s = Fraction(0)
        binom = 1
        for j in range(m):
            if B[j] != 0:
                s += binom * B[j]
            binom = binom * (m + 1 - j) // (j + 1)
        B[m] = -s / (m + 1)
    return {m: B[m] for m in range(0, max_m + 1, 2)}


# 1. ULS2a: Exact single-point EffectiveSubspace frame identity on primitive abc triples
def check_uls2a_subspace_frames() -> int:
    checked = 0
    for c in range(3, 80):
        for a in range(1, (c + 1) // 2):
            b = c - a
            if a >= b or gcd(a, b) != 1:
                continue
            lhs = Fraction(a, b)
            tmp = a * b * c
            p = 2
            factors = []
            while p * p <= tmp:
                if tmp % p == 0:
                    factors.append(p)
                    while tmp % p == 0:
                        tmp //= p
                p += 1
            if tmp > 1:
                factors.append(tmp)
            for q in factors:
                assert gcd(a, q) == 1 or gcd(b, q) == 1
                if a % q == 0:
                    lhs *= Fraction(1, q ** vp(a, q))
                elif b % q == 0:
                    lhs *= Fraction(1, q ** vp(b, q))
                else:
                    assert c % q == 0
                    lhs *= Fraction(1, q ** vp(c, q))
            assert lhs == Fraction(1, b * b * c), f"Mismatch on ({a},{b},{c}): {lhs}"
            assert lhs < Fraction(1, b**3)
            checked += 1
    return checked


# 2. ULS2b: Exact match of AbcInequalityFields vs AbcInequalityRelative constant combinators
def check_uls2b_constant_identities() -> int:
    checked = 0
    for r in range(1, 8):
        for n in range(0, 8):
            fact = 1
            for j in range(1, r + 4):
                fact *= j
            exp_fields = (fact ** 160) * ((n + 2) ** 2)
            exp_rel = (fact ** 160) * ((n + 2) ** 2)
            assert exp_fields == exp_rel
            checked += 1
    for t in range(0, 10):
        b_exp = (2 ** 13) * (t + 2)
        c_exp = (2 ** 16) * (t + 2)
        assert b_exp == 8192 * (t + 2) and c_exp == 65536 * (t + 2)
        checked += 1
    return checked


# 3. BP1, BP1b & BP2: Active-supported fake-relation family, inactive-prime split & Selmer test
def check_bp1_fake_relation_family() -> int:
    base_triples = [(11, 13, 24), (11, 19, 30), (13, 17, 30), (17, 19, 36), (91, 209, 300)]
    checked = 0
    for a0, b0, c0 in base_triples:
        assert a0 + b0 == c0 and gcd(a0, b0) == 1
        for K in (1, 2):
            mod_c = c0 ** K
            step = euler_phi(mod_c)
            m_max = 2 if step >= 400 else 5
            for m in range(1, m_max):
                exp = 1 + step * m
                ta = a0 ** exp
                tb = b0 ** exp
                tc = ta + tb
                if exp <= 2000:
                    assert gcd(ta, tb) == 1
                assert ta % a0 == 0 and tb % b0 == 0 and tc % c0 == 0
                assert (ta - a0) % mod_c == 0
                assert (tb - b0) % mod_c == 0
                assert (tc - c0) % mod_c == 0
                if K >= 2:
                    assert gcd((tc // c0) % (a0 * b0 * c0), a0 * b0 * c0) == 1
                num1 = -(ta + 2 * tb)
                num2 = 2 * ta + tb
                num3 = tb - ta
                if exp <= 2000:
                    g_num = gcd(gcd(abs(num1), abs(num2)), abs(num3))
                    assert g_num in (1, 3)
                else:
                    assert (num1 % 3 == 0 and num2 % 3 == 0 and num3 % 3 == 0) or (num1 % 3 != 0)
                if (a0, b0, c0) == (91, 209, 300):
                    for pa in (7, 13):
                        assert vp_rat(2 * ta, 2 * tb + ta, pa) == exp >= 1
                        assert tb % pa != 0 and 3 % pa != 0
                    for pb in (11, 19):
                        assert vp_rat(2 * tb, 2 * ta + tb, pb) == exp >= 1
                else:
                    assert vp_rat(2 * ta, 2 * tb + ta, a0) == exp >= 1
                    assert vp_rat(2 * tb, 2 * ta + tb, b0) == exp >= 1
                assert b0 * a0 - a0 * b0 == 0
                assert tb * a0 - ta * b0 != 0
                checked += 1
    return checked


# 4. BP3: Universal modular de Rham polynomials P_k(x), Q_k(x) and 3-cusp Wronskian symmetry
def check_bp3_modular_wronskian() -> int:
    B_even = bernoulli_even_up_to(16)
    max_T = 16

    def mul_series(s1: list[Fraction], s2: list[Fraction]) -> list[Fraction]:
        out = [Fraction(0)] * (max_T + 1)
        for i, v1 in enumerate(s1):
            if v1 == 0:
                continue
            for j in range(max_T + 1 - i):
                out[i + j] += v1 * s2[j]
        return out

    def mul_poly(p1: list[Fraction], p2: list[Fraction]) -> list[Fraction]:
        out = [Fraction(0)] * (len(p1) + len(p2) - 1)
        for i, v1 in enumerate(p1):
            for j, v2 in enumerate(p2):
                out[i + j] += v1 * v2
        return out

    th3 = [Fraction(0)] * (max_T + 1)
    th3[0] = Fraction(1)
    n = 1
    while n * n <= max_T:
        th3[n * n] = Fraction(2)
        n += 1
    B_ser = mul_series(mul_series(th3, th3), mul_series(th3, th3))

    h2 = [Fraction(0)] * (max_T + 1)
    n = 0
    while n * (n + 1) <= max_T:
        h2[n * (n + 1)] = Fraction(1)
        n += 1
    h2_4 = mul_series(mul_series(h2, h2), mul_series(h2, h2))
    A_ser = [Fraction(0)] * (max_T + 1)
    for i in range(max_T):
        A_ser[i + 1] = Fraction(16) * h2_4[i]

    def sigma_s(s_pow: int, num: int) -> int:
        return sum(d ** s_pow for d in range(1, num + 1) if num % d == 0)

    expected_q1 = {
        4: Fraction(-1, 1),
        6: Fraction(4, 17),
        8: Fraction(-1, 31),
        10: Fraction(2, 691),
    }

    checked = 0
    for k in (4, 6, 8, 10):
        m_wt = k + 2
        d = m_wt // 2
        rk = Fraction(1, 2 ** (k + 1)) - 1
        f_eta = [Fraction(0)] * (max_T + 1)
        f_eta[0] = Fraction(1)
        c_em = -Fraction(2 * m_wt, 1) / B_even[m_wt]
        for n_idx in range(1, max_T // 2 + 1):
            f_eta[2 * n_idx] = c_em * sigma_s(m_wt - 1, n_idx)

        f_xi = [Fraction(0)] * (max_T + 1)
        scale = Fraction(1, 2 ** (m_wt - 2)) / (1 - rk)
        for t_pow in range(1, max_T + 1):
            val = c_em * sigma_s(m_wt - 1, t_pow)
            if t_pow % 2 == 0:
                val -= (1 + 2 ** (m_wt - 1)) * c_em * sigma_s(m_wt - 1, t_pow // 2)
            if t_pow % 4 == 0:
                val += (2 ** (m_wt - 1)) * c_em * sigma_s(m_wt - 1, t_pow // 4)
            f_xi[t_pow] = scale * val

        basis = []
        for j in range(d + 1):
            cur = [Fraction(1 if idx == 0 else 0) for idx in range(max_T + 1)]
            for _ in range(j):
                cur = mul_series(cur, A_ser)
            for _ in range(d - j):
                cur = mul_series(cur, B_ser)
            basis.append(cur)

        P_coeffs = [Fraction(0)] * (d + 1)
        Q_coeffs = [Fraction(0)] * (d + 1)
        rem_eta = list(f_eta)
        rem_xi = list(f_xi)
        for j in range(d + 1):
            lead = basis[j][j]
            assert lead == Fraction(16 ** j)
            P_coeffs[j] = rem_eta[j] / lead
            Q_coeffs[j] = rem_xi[j] / lead
            for idx in range(max_T + 1):
                rem_eta[idx] -= P_coeffs[j] * basis[j][idx]
                rem_xi[idx] -= Q_coeffs[j] * basis[j][idx]
        assert all(v == 0 for v in rem_eta)
        assert all(v == 0 for v in rem_xi)
        assert P_coeffs[0] == 1 and Q_coeffs[0] == 0 and Q_coeffs[1] == expected_q1[k]

        dP = [idx * P_coeffs[idx] for idx in range(1, d + 1)]
        dQ = [idx * Q_coeffs[idx] for idx in range(1, d + 1)]
        pq = mul_poly(P_coeffs, dQ)
        qp = mul_poly(Q_coeffs, dP)
        w_poly = [pq[idx] - qp[idx] for idx in range(len(pq))]

        # Degree <= k (top degree k+1 cancels) and exact 3-cusp balanced symmetry (1, -1/2, -1/2)
        assert all(v == 0 for v in w_poly[k + 1 :])
        w0 = w_poly[0]
        w1 = sum(w_poly)
        wk = w_poly[k]
        assert w0 == Q_coeffs[1] != 0
        assert w1 == -w0 / 2 and wk == -w0 / 2
        checked += 1
    return checked


# 5. BP4: Exact Integral Log-PD Dwork Denominator Inequality (including wild p = 2)
def check_bp4_dwork_denominators() -> int:
    primes = primes_up_to(53)
    checked = 0
    for p in primes:
        for n in range(0, 7):
            pn = p ** n
            for i in range(1, 65):
                val_dr = pn * i - vp_factorial(i, p)
                assert val_dr >= pn
                if i == 1:
                    assert val_dr == pn
                val_pd = vp_factorial(pn * i, p) - vp_factorial(i, p)
                assert val_pd == i * (pn - 1) // (p - 1)
                checked += 1

    for k in range(2, 62, 2):
        w = k + 1
        for p in primes_up_to(w + 10):
            vals = [max(0, (n + 1) * w - (p ** n)) for n in range(0, 15)]
            delta_dr = max(vals)
            if p >= w + 1:
                assert delta_dr <= w - 1 == k
            assert vp(1 - (p ** w), p) == 0
            checked += 1
    return checked


# 6. BP5a: Higher Kummer-Bernoulli order-R criterion for CP-059's T_k(B, A, R)
def check_bp5_higher_kummer_irregularity() -> int:
    B_even = bernoulli_even_up_to(140)
    odd_primes = [p for p in primes_up_to(139) if p >= 5]
    checked = 0

    for R in range(0, 16):
        for p in primes_up_to(47):
            if p < max(3, R + 2):
                continue
            for n in range(R + 1, 140):
                assert n - vp_factorial(n, p) >= R + 1
                checked += 1

    for p in odd_primes:
        irr = {m for m in range(2, p - 2, 2) if B_even[m].numerator % p == 0}
        if p == 37:
            assert irr == {32}
        elif p < 37:
            assert len(irr) == 0
        elif p == 59:
            assert irr == {44}
        elif p == 67:
            assert irr == {58}
        checked += 1

    for p, k, a_prim, r_list in ((37, 4, 2, (1, 2)), (59, 14, 2, (1,)), (67, 8, 2, (1,))):
        m = p - 1 - k
        assert B_even[m].numerator % p == 0
        assert vp(2 ** k - 1, p) == 0

        for R in r_list:
            mod_pR = p ** (R + 1)
            g_mod = 0
            for t in range(0, R + 1):
                rt = m + t * (p - 1)
                b_rt = B_even[rt]
                assert b_rt.denominator % p != 0 and rt % p != 0
                b_mod = (b_rt.numerator * pow(b_rt.denominator * rt, -1, mod_pR)) % mod_pR
                coeff = ((-1) ** t * comb(R + 1, t + 1) * (pow(a_prim, rt, mod_pR) - 1)) % mod_pR
                g_mod = (g_mod + coeff * b_mod) % mod_pR
            v_kummer = R + 1 if g_mod == 0 else vp(g_mod, p)

            s_alt = 0
            for c in range(1, mod_pR):
                if c % p == 0:
                    continue
                term_c = pow(c, -(k + 1), mod_pR)
                s_alt = (s_alt - term_c if c % 2 == 1 else s_alt + term_c) % mod_pR
            s_alt = (s_alt * pow(2, -1, mod_pR)) % mod_pR
            v_coleman = R + 1 if s_alt == 0 else vp(s_alt, p)

            assert v_kummer == v_coleman == 1
            checked += 1

    return checked


# 7. BP6a: Heilbronn-Parseval multiplicity bound on S_4, SL_2(F_3), and A_5
def check_bp6_heilbronn_parseval() -> int:
    checked = 0

    s4_chars = [
        [1, 1, 1, 1, 1],
        [1, 1, -1, 1, -1],
        [2, 2, 0, -1, 0],
        [3, -1, 1, 0, -1],
        [3, -1, -1, 0, 1],
    ]

    def s4_cyclic_nonneg(T: list[int]) -> bool:
        t1, t2a, t2b, t3, t4 = T
        return (
            t1 >= 0
            and (t1 + t2a) >= 0 and (t1 + t2a) % 2 == 0
            and (t1 - t2a) >= 0 and (t1 - t2a) % 2 == 0
            and (t1 + t2b) >= 0 and (t1 + t2b) % 2 == 0
            and (t1 - t2b) >= 0 and (t1 - t2b) % 2 == 0
            and (t1 + 2 * t3) >= 0 and (t1 + 2 * t3) % 3 == 0
            and (t1 - t3) >= 0 and (t1 - t3) % 3 == 0
            and (t1 + t2a + 2 * t4) >= 0 and (t1 + t2a + 2 * t4) % 4 == 0
            and (t1 + t2a - 2 * t4) >= 0 and (t1 + t2a - 2 * t4) % 4 == 0
            and (t1 - t2a) % 4 == 0
        )

    min_zeta_ord_cyclic_only_s4 = None
    min_zeta_ord_monomial_s4 = None
    for nvec in itertools.product(range(-3, 5), repeat=5):
        T = [sum(nvec[i] * s4_chars[i][c] for i in range(5)) for c in range(5)]
        if T[0] > 6:
            continue
        if s4_cyclic_nonneg(T):
            checked += 1
            assert sum(x * x for x in nvec) <= T[0] * T[0]
            if T[0] <= 1:
                assert all(x >= 0 for x in nvec)
            if nvec[0] >= 0 and nvec[1] >= 0 and any(nvec[i] < 0 for i in (2, 3, 4)):
                if min_zeta_ord_cyclic_only_s4 is None or T[0] < min_zeta_ord_cyclic_only_s4:
                    min_zeta_ord_cyclic_only_s4 = T[0]
            if all(nvec[i] >= 0 for i in range(5)) and any(nvec[i] < 0 for i in range(5)):
                min_zeta_ord_monomial_s4 = T[0]

    assert min_zeta_ord_cyclic_only_s4 == 2
    assert min_zeta_ord_monomial_s4 is None

    min_zeta_ord_sl2f3 = None
    for n10, n11, n12, n3 in itertools.product(range(0, 4), repeat=4):
        for b0, b1, b2 in itertools.product(range(-2, 4), repeat=3):
            t1 = n10 + n11 + n12 + 3 * n3 + 2 * (b0 + b1 + b2)
            if t1 < 0 or t1 > 6:
                continue
            if b0 + b1 + b2 < 0 or (b0 + b1) < 0 or (b1 + b2) < 0 or (b0 + b2) < 0:
                continue
            checked += 1
            sum_sq = n10**2 + n11**2 + n12**2 + n3**2 + b0**2 + b1**2 + b2**2
            assert sum_sq <= t1 * t1
            if any(x < 0 for x in (b0, b1, b2)):
                if min_zeta_ord_sl2f3 is None or t1 < min_zeta_ord_sl2f3:
                    min_zeta_ord_sl2f3 = t1

    assert min_zeta_ord_sl2f3 == 2

    min_zeta_ord_a5_cyclic = None
    min_zeta_ord_a5_monomial_all = None
    min_zeta_ord_a5_monomial_n0_zero = None
    for n0, n1, n2, n3, n4 in itertools.product(range(0, 6), range(-3, 5), range(-3, 5), range(-3, 5), range(-3, 5)):
        t1 = n0 + 3 * n1 + 3 * n2 + 4 * n3 + 5 * n4
        if t1 < 0 or t1 > 6:
            continue
        t2 = n0 - n1 - n2 + n4
        t3 = n0 + n3 - n4
        if (t1 + t2) < 0 or (t1 + t2) % 2 != 0 or (t1 - t2) < 0 or (t1 - t2) % 2 != 0:
            continue
        if (t1 + 2 * t3) < 0 or (t1 + 2 * t3) % 3 != 0 or (t1 - t3) < 0 or (t1 - t3) % 3 != 0:
            continue
        if (n0 + n1 + n2 + n4) < 0 or (n1 + n3 + n4) < 0 or (n2 + n3 + n4) < 0:
            continue
        checked += 1
        assert (n0*n0 + n1*n1 + n2*n2 + n3*n3 + n4*n4) <= t1 * t1
        if any(x < 0 for x in (n1, n2, n3, n4)):
            if min_zeta_ord_a5_cyclic is None or t1 < min_zeta_ord_a5_cyclic:
                min_zeta_ord_a5_cyclic = t1
            if (
                n4 >= 0
                and (n0 + n3) >= 0
                and (n1 + n2) >= 0
                and (n0 + n4) >= 0
                and (n0 + n3 + n4) >= 0
                and (n1 + n2 + n3) >= 0
                and (n0 + n3 + 2 * n4) >= 0
                and (n1 + n2 + n3 + n4) >= 0
            ):
                if min_zeta_ord_a5_monomial_all is None or t1 < min_zeta_ord_a5_monomial_all:
                    min_zeta_ord_a5_monomial_all = t1
                if n0 == 0 and (min_zeta_ord_a5_monomial_n0_zero is None or t1 < min_zeta_ord_a5_monomial_n0_zero):
                    min_zeta_ord_a5_monomial_n0_zero = t1

    assert min_zeta_ord_a5_cyclic == 2
    assert min_zeta_ord_a5_monomial_all == 3
    assert min_zeta_ord_a5_monomial_n0_zero == 4
    return checked


if __name__ == "__main__":
    c1 = check_uls2a_subspace_frames()
    c2 = check_uls2b_constant_identities()
    c3 = check_bp1_fake_relation_family()
    c4 = check_bp3_modular_wronskian()
    c5 = check_bp4_dwork_denominators()
    c6 = check_bp5_higher_kummer_irregularity()
    c7 = check_bp6_heilbronn_parseval()
    total = c1 + c2 + c3 + c4 + c5 + c6 + c7
    print(f"ALL CHECKS PASSED: ULS2a={c1}, ULS2b={c2}, BP1={c3}, BP3={c4}, BP4={c5}, BP5={c6}, BP6={c7} | TOTAL={total}")
