"""Independent second-verifier recomputation for WC4 (Chapter 28) and chi_43 (Chapter 39).

Uses mpmath at 80 decimal digits (cross-checked at 120 digits) and Python's
standard-library fractions.Fraction. Written independently without reusing code
from research/independent/wc4-independent-verification/ or computations/.
"""
from fractions import Fraction
from mpmath import mp


def compute_wc4_mpmath(dps: int = 80) -> dict[str, mp.mpf]:
    with mp.workdps(dps):
        three_quarters = mp.mpf(3) / mp.mpf(4)
        four_over_pi = mp.mpf(4) / mp.pi
        log_4_pi = mp.log(four_over_pi)

        def symbol_S(y: mp.mpf) -> mp.mpf:
            z = mp.mpc(three_quarters, y / mp.mpf(2))
            return log_4_pi + mp.re(mp.psi(0, z))

        s0 = symbol_S(mp.mpf(0))
        s0_closed = mp.pi / mp.mpf(2) - mp.euler - mp.log(mp.mpf(2) * mp.pi)

        # Bracket and solve S(y) = 1 on [4, 5] via secant/Illinois refinement
        y_root = mp.findroot(lambda t: symbol_S(t) - mp.mpf(1), (mp.mpf(4), mp.mpf(5)), solver="anderson")
        eps = mp.mpf(10) ** (-dps + 10)
        assert symbol_S(y_root - eps) < mp.mpf(1) < symbol_S(y_root + eps), "Root enclosure failed"

        integral_ts, err_ts = mp.quad(lambda t: mp.mpf(1) - symbol_S(t), [mp.mpf(0), y_root], error=True, method="tanh-sinh")
        integral_gl, err_gl = mp.quad(lambda t: mp.mpf(1) - symbol_S(t), [mp.mpf(0), y_root], error=True, method="gauss-legendre")
        A1 = integral_ts / mp.pi
        A1_gl = integral_gl / mp.pi

        L_wc4 = mp.mpf(4) / mp.mpf(5)
        cert_4_5 = mp.mpf(1) - L_wc4 * A1
        cert_log3 = mp.mpf(1) - mp.log(mp.mpf(3)) * A1
        inv_A1 = mp.mpf(1) / A1

        # Negative control: even-character shift 1/4 instead of 3/4
        one_quarter = mp.mpf(1) / mp.mpf(4)

        def symbol_S_wrong(y: mp.mpf) -> mp.mpf:
            z = mp.mpc(one_quarter, y / mp.mpf(2))
            return log_4_pi + mp.re(mp.psi(0, z))

        s0_wrong = symbol_S_wrong(mp.mpf(0))
        y_root_wrong = mp.findroot(lambda t: symbol_S_wrong(t) - mp.mpf(1), (mp.mpf(4), mp.mpf(5)), solver="anderson")
        A1_wrong = mp.quad(lambda t: mp.mpf(1) - symbol_S_wrong(t), [mp.mpf(0), y_root_wrong], method="tanh-sinh") / mp.pi
        cert_4_5_wrong = mp.mpf(1) - L_wc4 * A1_wrong
        cert_log3_wrong = mp.mpf(1) - mp.log(mp.mpf(3)) * A1_wrong

        return {
            "s0": s0,
            "s0_closed_diff": abs(s0 - s0_closed),
            "y_root": y_root,
            "A1": A1,
            "A1_quad_diff": abs(A1 - A1_gl),
            "A1_ts_err": err_ts / mp.pi,
            "A1_gl_err": err_gl / mp.pi,
            "cert_4_5": cert_4_5,
            "cert_log3": cert_log3,
            "inv_A1": inv_A1,
            "s0_wrong": s0_wrong,
            "y_root_wrong": y_root_wrong,
            "A1_wrong": A1_wrong,
            "cert_4_5_wrong": cert_4_5_wrong,
            "cert_log3_wrong": cert_log3_wrong,
        }


def s_lower_rational(y: Fraction) -> Fraction:
    half_y_sq = (y / 2) ** 2
    acc = Fraction(-17, 20)
    for n in range(10):
        a = Fraction(n) + Fraction(3, 4)
        acc += half_y_sq / (a * (a * a + half_y_sq))
    return acc


def compute_wc4_rationals() -> None:
    print("=== WC4 Exact Rational Recomputation (fractions.Fraction) ===")
    s4 = s_lower_rational(Fraction(4))
    s5 = s_lower_rational(Fraction(5))
    print(f"s(4) exact = {mp.nstr(mp.mpf(s4.numerator) / mp.mpf(s4.denominator), 30)} (< 1: {s4 < 1})")
    print(f"s(5) exact = {mp.nstr(mp.mpf(s5.numerator) / mp.mpf(s5.denominator), 30)} (> 1: {s5 > 1})")
    print(f"s(5) numerator digits: {len(str(s5.numerator))}, denominator digits: {len(str(s5.denominator))}")

    # Find exact grid index j where s(j/20) crosses 1
    positive_indices = []
    terms = []
    for j in range(100):
        yj = Fraction(j, 20)
        val = Fraction(1) - s_lower_rational(yj)
        clipped = val if val > 0 else Fraction(0)
        if clipped > 0:
            positive_indices.append(j)
        terms.append(clipped)

    last_pos_j = positive_indices[-1]
    print(f"Positive (1 - s(j/20))_+ indices: 0 .. {last_pos_j} (count = {len(positive_indices)} of 100)")
    print(
        f"At j={last_pos_j} (y={float(Fraction(last_pos_j, 20)):.2f}): s(y) = "
        f"{float(s_lower_rational(Fraction(last_pos_j, 20))):.12f} < 1"
    )
    if last_pos_j + 1 < 100:
        j_next = last_pos_j + 1
        print(
            f"At j={j_next} (y={float(Fraction(j_next, 20)):.2f}): s(y) = "
            f"{float(s_lower_rational(Fraction(j_next, 20))):.12f} >= 1"
        )
    print(f"At j=99 (y=4.95): s(4.95) = {float(s_lower_rational(Fraction(99, 20))):.12f}, (1 - s(4.95))_+ = {terms[99]}")

    denom_factor = Fraction(20) * Fraction(157, 50)  # 314/5
    r100 = sum(terms, Fraction(0)) / denom_factor
    r99 = sum(terms[:99], Fraction(0)) / denom_factor
    bound = Fraction(23, 20)
    with mp.workdps(50):
        r100_dec = mp.mpf(r100.numerator) / mp.mpf(r100.denominator)
        print(f"20 * (157/50) = {denom_factor}")
        print(f"R_100 < 23/20: {r100 < bound}")
        print(f"R_100 == R_99: {r100 == r99} (because term j=99 is {terms[99]}!)")
        print(f"R_100 decimal (45 digits) = {mp.nstr(r100_dec, 45)}")
        print(f"23/20 - R_100 decimal     = {mp.nstr(mp.mpf('1.15') - r100_dec, 30)}")
        cert_from_r100 = Fraction(1) - Fraction(4, 5) * r100
        cert_dec = mp.mpf(cert_from_r100.numerator) / mp.mpf(cert_from_r100.denominator)
        print(f"1 - (4/5)*R_100 decimal   = {mp.nstr(cert_dec, 45)} (> 2/25 = 0.08: {cert_from_r100 > Fraction(2, 25)})")
        print(f"1 - (4/5)*(23/20) exact   = {Fraction(1) - Fraction(4, 5) * Fraction(23, 20)}")


def compute_chi43() -> None:
    print("\n=== Chapter 39 (chi_43, L = 3/2) Exact Rational & mpmath (80 dps) ===")
    baseline = (
        Fraction(94, 25)
        - Fraction(573, 500)
        - Fraction(29, 50)
        + Fraction(157, 100)
        - 3 * Fraction(347, 500)
    )
    gamma_term = Fraction(2, 3) * (Fraction(81, 250) + Fraction(21, 200))
    prime_penalty = Fraction(3, 2) * Fraction(347, 500) + Fraction(1099, 1000) / Fraction(433, 250)
    total_rational = baseline + gamma_term - prime_penalty
    target = Fraction(57361, 433000)
    print(f"baseline      = {baseline}")
    print(f"gamma_term    = {gamma_term}")
    print(f"prime_penalty = {prime_penalty}")
    print(f"total         = {total_rational} (matches 57361/433000: {total_rational == target}, > 1/8: {total_rational > Fraction(1, 8)})")

    with mp.workdps(80):
        rat_dec = mp.mpf(total_rational.numerator) / mp.mpf(total_rational.denominator)
        print(f"57361/433000 (45 digits)  = {mp.nstr(rat_dec, 45)}")
        print(f"57361/433000 - 1/8        = {mp.nstr(rat_dec - mp.mpf(1)/mp.mpf(8), 30)}")

        checks = [
            ("1/2 < log 2", mp.log(2) - mp.mpf(1) / 2),
            ("log 2 < 3/4", mp.mpf(3) / 4 - mp.log(2)),
            ("3/4 < log 3", mp.log(3) - mp.mpf(3) / 4),
            ("log 3 < 3/2", mp.mpf(3) / 2 - mp.log(3)),
            ("log 5 > 3/2", mp.log(5) - mp.mpf(3) / 2),
            ("log 43 > 94/25", mp.log(43) - mp.mpf(94) / 25),
            ("log pi < 573/500", mp.mpf(573) / 500 - mp.log(mp.pi)),
            ("gamma < 29/50", mp.mpf(29) / 50 - mp.euler),
            ("log 2 < 347/500", mp.mpf(347) / 500 - mp.log(2)),
            ("log 3 < 1099/1000", mp.mpf(1099) / 1000 - mp.log(3)),
            ("sqrt(3) > 433/250", mp.sqrt(3) - mp.mpf(433) / 250),
            ("pi/2 > 157/100", mp.pi / 2 - mp.mpf(157) / 100),
            ("exp(-9/8) > 81/250", mp.exp(-mp.mpf(9) / 8) - mp.mpf(81) / 250),
            ("exp(-9/4) > 21/200", mp.exp(-mp.mpf(9) / 4) - mp.mpf(21) / 200),
        ]
        for label, margin in checks:
            assert margin > 0, f"FAILED: {label}"
            print(f"  PASS {label:<22s} | positive slack = {mp.nstr(margin, 20)}")

        true_expr = (
            mp.log(43)
            - mp.log(mp.pi)
            - mp.euler
            + mp.pi / 2
            - 3 * mp.log(2)
            + (mp.mpf(2) / 3) * (mp.exp(-mp.mpf(9) / 8) + mp.exp(-mp.mpf(9) / 4))
            - (mp.mpf(3) / 2 * mp.log(2) + mp.log(3) / mp.sqrt(3))
        )
        # Also verify against -A_{chi_43} = -(log pi - psi(3/4)) = -log pi + pi/2 - gamma - 3 log 2
        psi_3_4 = mp.psi(0, mp.mpf(3) / 4)
        A_chi43 = mp.log(mp.pi) - psi_3_4
        baseline_from_psi = mp.log(43) - A_chi43
        baseline_formula = mp.log(43) - mp.log(mp.pi) - mp.euler + mp.pi / 2 - 3 * mp.log(2)
        print(f"|baseline_from_psi - baseline_formula| = {mp.nstr(abs(baseline_from_psi - baseline_formula), 10)}")
        print(f"true_expr (45 digits)     = {mp.nstr(true_expr, 45)}")
        print(f"margin over 1/8           = {mp.nstr(true_expr - mp.mpf(1)/mp.mpf(8), 45)}")


def main() -> None:
    r80 = compute_wc4_mpmath(80)
    r120 = compute_wc4_mpmath(120)
    with mp.workdps(80):
        print("=== WC4 Independent mpmath Recomputation (80 dps, checked vs 120 dps) ===")
        for key in ["s0", "y_root", "A1", "cert_4_5", "cert_log3", "inv_A1"]:
            diff = abs(r80[key] - r120[key])
            print(f"{key:<12s} = {mp.nstr(r80[key], 45)}  (|80dps-120dps| = {mp.nstr(diff, 5)})")
        print(f"|S(0) - (pi/2 - gamma - log(2pi))| = {mp.nstr(r80['s0_closed_diff'], 10)}")
        print(f"|A1_tanh_sinh - A1_gauss_legendre| = {mp.nstr(r80['A1_quad_diff'], 10)}")
        print("--- Negative control (shift 1/4 instead of 3/4) ---")
        for key in ["s0_wrong", "y_root_wrong", "A1_wrong", "cert_4_5_wrong", "cert_log3_wrong"]:
            print(f"{key:<16s} = {mp.nstr(r80[key], 30)}")
    print()
    compute_wc4_rationals()
    compute_chi43()


if __name__ == "__main__":
    main()
