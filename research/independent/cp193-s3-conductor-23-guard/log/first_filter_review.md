# First-filter review — S3 channel of conductor 23 (guard, Lean, exact script)

Reviewer: same model family as the producer (first filter only, NOT a cross-family verification).
Date: 2026-12-27. Nothing edited, committed, pushed or sent. Lean was not compiled. `s3_23_guard.py` was not run.
Scripts of this review (same directory): `t1.py`, `t1b.py` (python-flint semantics), `t2.py` (isolated K1b/K1c and
error-radius construction), `t3.py` (mpmath spot checks). Each ran on core 3, niced, under 2 minutes.

Summary: the analytic content of the guard is correct (every bound re-derived by hand, items 6–16). The script as
written cannot produce a passing run: one line raises `TypeError` (item 1) and one control fails by construction
(item 2). Three soundness defects of the ball handling have no practical effect on the numbers but break the claim
"certified" as stated (items 3, 4, 5). Lean and the exact script are adequate with the caveats of items 20–26.

## A. Blocking (the guard cannot pass as written)

1. **ERROR — line 107 `return r.imag.atan2(r.real)` raises in the installed python-flint (0.9.0).**
   `arb.atan2` is a two-argument static function there. Measured (`t1b.py`):
   `r.imag.atan2(r.real)` → `TypeError('atan2() takes exactly 2 positional arguments (1 given)')`;
   `arb.atan2(arb(1), arb(0))` → `1.570796327` (first argument = y). The first segment whose half-plane test succeeds
   will therefore crash the run (traceback, exit code 1, no JSON). The run in progress (`s3_23_guard.py 12`) will hit
   this after the coefficient stage. Fix: `arb.atan2(r.imag, r.real)`. The argument-principle, K3, K4 code has thus
   never executed in this form; items 13–16 below are a reading of the logic, not of a run.

2. **ERROR (control cannot pass) — K1b, line 95, `d_ld < 1e-3`.** `rel(a, b)` is an upper bound of |a−b|/|b| and `b =
   dirichlet(s)` carries the tail radius `tl = 2 N^(3/2−σ)/(σ−3/2)` = 0.01633 at σ = 2, N = 60000, while |L(2, f)| ≈
   0.675. So `rel` ≥ 0.0163/0.675·(…) regardless of the agreement. Measured with an isolated copy (`t2.py`): s = 2 →
   0.0351; s = 2+3i → 0.0197; both > 1e-3, so K1b prints FAIL and the exit code is 1. The midpoints agree to 2.5e-9
   and 1.3e-9, so nothing is wrong mathematically: the tolerance is inconsistent with the tail bound
   (|a(n)| ≤ 2√n at σ = 2 is too weak for 1e-3; either take σ = 3 or 4, or use |a(n)| ≤ d(n), or loosen to 5e-2).

## B. Soundness defects (results numerically unaffected, "certified" not justified as written)

3. **ERROR (formal) — line 59–60, radius of C_k underflows to 0.** `e = float((tail_x + tail_n + …).upper())` is an
   IEEE double; the bounds are below 1e-308 for k ≥ ~42. Measured (`t2.py`): k = 39 → 4.54e-303; k = 45 → `0.0`
   (true bound 4.18e-332); k = 100 → `0.0` (2.85e-598); k = 330 → `0.0` (2.51e-1711). `I.imag` is exactly 0, so for
   k ≥ ~42 the two tail bounds are not added at all: `c = main + arb(0, 0.0)`. The quadrature radius of `main` happens
   to be much larger (k = 45: 3.0e-203 against 4.2e-332), so no number changes, but the ball is not the one the
   docstring claims. Fix: keep the bound in Arb, e.g. `c = main + (tail_x + tail_n)*arb(0, 1)`.

4. **GAP — `float(x.upper())` rounds to nearest, not up** (lines 59, 66, 82, 87, 104). Measured (`t1.py`):
   `float((arb(1)/3).upper())` is below 1/3 by 1/54043195528445952; for 6/d, d odd in [3, 4000), 1065 of 1999 floats
   are below the true value. Consequences:
   - line 66 `ST = float(STAIL.upper())` has no safety factor (line 60 has `*1.0000001`, line 66 does not);
   - line 104, the box of `seg_arg`: the float half-width can be below |ha|. It is rescued only by the conversion
     float → radius, which rounds up to 30 bits with a strict excess (`arb(0, 0.5).rad()` = 0.50000000093). For the
     T = 12, STEP = 1/16 subdivision (193 segments per unit of the right edge, half-lengths 6/193·2^−j, not dyadic) I
     checked 836 boxes (4 bisection levels): all contain both endpoints. So sound in practice, by an implementation
     detail of `mag`, not by construction. Fix: build radii in Arb (`arb(0,1)*abs(ha.real)`), never through `float`.

5. **GAP — comment of line 128 is false: "|z − pl| <= 5 in the control box".** Box 1/8 ≤ Re z ≤ 5/8, |Im z| ≤ 4,
   pl = 0.3 + 3.4i: at Im z = −4 the distance is 7.4. The enclosure is nevertheless sound by slack: the true error is
   δ(z)(z − pl) with |δ| ≤ ST (modulus), so its modulus is ≤ 7.41·ST, and `eb*acb(arb(0,5), arb(0,5))` is a square of
   half-side 10·ST (product of two squares), which contains the disc of radius 7.41·ST. Control only; replace 5 by 8.

## C. Analytic claims of `s3_23_guard.py` (hand derivations)

6. **OK — (a) φ(1/y) = y φ(y).** φ(y) = f(iy/√23) = η(iy/√23) η(iy√23), q = e^(−2πy/√23) = e^(−cy). With
   η(−1/z) = √(z/i) η(z): η(i/(y√23)) = η(−1/(iy√23)) = √(y√23) η(iy√23) and η(i√23/y) = η(−1/(iy/√23)) =
   √(y/√23) η(iy/√23). Product of the factors: √(y√23 · y/√23) = y. No extra sign or constant: the two η swap.
   Numerically |φ(1/y) − yφ(y)| < 1e-21 at y = 1, 1.3, 2, 5 (`t3.py`).

7. **OK — (a) F(z) = ∫_0^∞ W(x) 2cosh(zx) dx, W(x) = φ(e^x) e^(x/2); sign +1.** Λ(s) = c^(−s) Γ(s) L(s) = ∫_0^∞ φ(y)
   y^(s−1) dy (term by term, ∫ e^(−cny) y^(s−1) dy = Γ(s)(cn)^(−s)). On (0,1) put y → 1/y: ∫_1^∞ φ(1/y) y^(−s−1) dy =
   ∫_1^∞ φ(y) y^(−s) dy. So Λ(s) = ∫_1^∞ φ(y)(y^(s−1) + y^(−s)) dy = Λ(1−s) (sign +1, no polar term since f is a cusp
   form). With s = 1/2 + z, y = e^x, dy = e^x dx: (e^(x(z−1/2)) + e^(−x(z+1/2))) e^x = e^(x/2)·2cosh(zx). Exponent
   e^(x/2) correct. F entire, even, real on both axes (a(n) real; cosh(itx) = cos(tx)), F(z̄) = conj F(z). C_k =
   (2/(2k)!) ∫ W x^(2k) dx by absolute convergence. Checks: F(0) by direct mpmath quadrature =
   0.26949882136316113167 = the C_0 of the guard's code path (`t2.py`); F(3/2) = 0.393136147 against the 3000-term
   Dirichlet value 0.393135695 (difference = Dirichlet truncation); the incomplete-gamma form in `Lam`
   (∫_1^∞ e^(−xy) y^(s−1) dy = x^(−s) Γ(s,x); ∫_1^∞ e^(−xy) y^(−s) dy = x^(s−1) Γ(1−s,x)) is the same split;
   `x.gamma_upper(s)` = Γ(s, x) confirmed against mpmath for acb arguments.

8. **GAP (unstated source) — (b) |a(n)| ≤ 2√n.** True, but it rests on a theorem nowhere cited or checked in the
   file: f is the normalised Hecke eigenform with Euler factors 1 − a(p)T + χ(p)T², a(p) ∈ {2, 0, −1} (Artin
   L-function of the 2-dimensional representation of S3; equivalently f = (θ_{x²+xy+6y²} − θ_{2x²+xy+3y²})/2). Then
   the local roots have modulus ≤ 1, |a(p^k)| ≤ k+1, |a(n)| ≤ d(n) ≤ 2√n (divisors pair off around √n). The exact
   script checks the Euler structure only for n < 6000; the bound is used for all n > 200. State the reference
   (Hecke / van der Blij 1952, or Deligne–Serre). Numerically max |a(n)|/(2√n) = 0.5 for n < 3000 (attained at n = 1).

9. **OK — (c) |φ(y)| ≤ 4 e^(−cy), y ≥ 1.** |φ| ≤ Σ 2n q^n = 2q/(1−q)², q = e^(−cy) ≤ e^(−c) = 0.2698 (c = 1.3101), so
   2/(1−q)² ≤ 2/0.5332 = 3.751 ≤ 4. Measured ratio |φ|/(4e^(−cy)) between 0.165 and 0.250 (tends to 1/4).

10. **OK — (d) `tail_x`.** (2/(2k)!) ∫_X^∞ 4 e^(−c e^x) e^(x/2) x^(2k) dx. With g(x) = −c e^x + x/2 + 2k ln x,
    g'(x) = −c e^x + 1/2 + 2k/x ≤ −λ for x ≥ X, λ = c e^X − 1/2 − 2k/X (c e^x increases, 2k/x decreases). So the
    integral is ≤ e^(g(X))/λ and the bound is 8 e^(X/2) e^(−c e^X) X^(2k)/(λ (2k)!): exactly line 56. λ > 0 is
    asserted (line 58; the assertion comes after the division, harmless). X = 7, K = 330: λ ≈ 1436.7 − 94.8.

11. **OK — (e) `tail_n`.** Σ_{n>M} |a(n)| q^n ≤ 2 Σ_{n≥M+1} n q^n = 2 q^(M+1) [(M+1)/(1−q) + q/(1−q)²] ≤
    2(M+1) q^(M+1)/(1−q)² (because (M+1)(1−q) + q ≤ M+1), and 1/(1−q)² ≤ 1/(1−e^(−c))² for y ≥ 1. With e^x ≥ 1+x:
    q^(M+1) ≤ e^(−c(M+1)) e^(−c(M+1)x). Then (2/(2k)!)·2(M+1)/(1−q_c)² · e^(−c(M+1)) ∫_0^∞ e^(−(c(M+1)−1/2)x) x^(2k) dx
    = 4(M+1) e^(−c(M+1)) /((1−q_c)² (c(M+1)−1/2)^(2k+1)): exactly line 57 (the (2k)! cancels, correctly absent).
    The quadrature integrand is the degree-M truncation (`APOL`), entire, so ignoring the `analytic` flag is right.

12. **OK — (f) `STAIL`, with one GAP on the domain.** With e^x ≥ 1 + x + x²/2 and c > 1/2: 4 e^(−c e^x) e^(x/2) ≤
    4 e^(−c) e^(−c x²/2). ∫_0^∞ x^(2k) e^(−c x²/2) dx = Γ(k+1/2)/(2 (c/2)^(k+1/2)), Γ(k+1/2) = (2k)! √π/(4^k k!). So
    |C_k| ≤ 4 e^(−c) √π √(2/c) · (2c)^(−k)/k! = D (2c)^(−k)/k!, and |C_k| R^(2k) ≤ D u^k/k!, u = R²/(2c): lines 63.
    Σ_{k>K} u^k/k! ≤ u^(K+1)/(K+1)! · 1/(1 − u/(K+2)); `arb(K + 2).gamma()` = Γ(K+2) = (K+1)!: correct. Measured: C_0,
    C_5, C_45 are below D(2c)^(−k)/k! (by factors 9, 1e3, 3e31). The (TB) square of half-side ST contains the disc.
    - Main contour, sign grid, bisection points: |z| ≤ √(1+T²) ≤ √(floor(T²+2)) = R − 1. OK (`int()` floors, and
      floor(T²+2) ≥ T²+1).
    - Boxes in `seg_arg`: every segment is axis-parallel, so the "box" is the segment itself. OK.
    - **GAP**: K3 reaches |z| = 3.25 and K4 reaches |z| = 4.05; K1a uses 3i and −3/4+2i. These are inside the disc
      only if R ≥ 4.05, i.e. T ≥ 2.83. Nothing asserts it; for small T the controls evaluate F where the tail bound
      does not hold. Fine at T = 12 (R = 13.08). Add `assert R > 5`, or define R from all points used.

13. **OK — (g) zeros in the full rectangle = 4 × quarter change/(2π).** Write Δ1 for (1,0)→(1,T), Δ2 for (1,T)→(0,T).
    F(z̄) = conj F(z) reverses the sign of arg, so the path (1,−T)→(1,0), which is the conjugate of the reverse of
    the first, has change +Δ1: right edge = 2Δ1. F(−z̄) = conj F(z) gives in the same way (0,T)→(−1,T) = +Δ2: top
    edge = 2Δ2. z → −z maps the contour to itself with the same orientation and F(−z) = F(z): left + bottom =
    2Δ1 + 2Δ2. Total 4(Δ1+Δ2), zeros = 2(Δ1+Δ2)/π = line 119. Hypotheses: F entire (yes), F ≠ 0 on the whole
    contour (certified on the quarter by the segment tests, transported by the symmetries), zeros counted with
    multiplicity, in the open rectangle = the closed one since the boundary carries none. `unique_fmpz` is the right
    test (the true value is an integer in the ball).

14. **OK (logic) — (h) the segment test.** m + ha = a, m − ha = b; `box` ⊇ {t·ha, |t| ≤ 1} (subject to item 4);
    `q(w)` = P(m+w). `ga`, `gb`, `q(box)+eb` each enclose the true G at their points with independent error terms,
    which is what is needed because δ(z) varies with z. If Re(G(z)/G(a)) > 0 on the segment, the continuous argument
    of G/G(a) starts at 0 and stays in (−π/2, π/2), so it equals the principal Arg at b. `img.real > 0` is True only
    when certain (checked: a ball straddling 0 gives False for both `> 0` and `< 0`), and a `ga` containing 0 gives a
    non-finite quotient, hence a subdivision. The sum over consecutive segments shares exact rational endpoints. The
    only defect is the call syntax of item 1 (the intended atan2(y = imag, x = real) is the right function).

15. **OK — (i) final inference, nothing circular.** Needed and available: (1) t → F(it) is real and continuous
    (analytic fact of item 7; the code takes `.real`, which encloses F(it)); (2) each bracket has two certified
    opposite signs, so one zero in the open interval; brackets come from disjoint grid cells; (3) evenness gives the
    mirror zero at −it, distinct because t > 0; (4) the count NZ is with multiplicity and there is no zero on the
    boundary (certified by the contour, which passes through iT). Then 2·(sign changes) ≤ NZ, and equality forces
    every zero to be one of these, simple. Not needed: F(0) ≠ 0 (a zero at 0 would be double and break the equality)
    and "every grid sign decided" (an undecided point can only lose a bracket). Both are harmless extra checks.

16. **WORDING — what "zeros" means.** The statement is about F = Λ, i.e. the non-trivial zeros. L(s, f) itself has a
    trivial zero at s = 0 (Λ(0) = Λ(1) = 0.2812 ≠ 0 and Γ has a pole), which is z = −1/2, inside |Re z| ≤ 1. Any
    sentence in the paper must say "zeros of Λ" (or "non-trivial zeros"), not "zeros of L(s, f) with −1/2 ≤ Re s ≤
    3/2". Spot check: first sign change of F(it) at t = 5.11568332881 (`t3.py`, non-rigorous).

## D. Programming points (vacuous passes, exit code)

17. **ERROR (control logic) — K1c, line 96, `d_m > 1e-2` uses an upper bound.** A "must differ" test needs a lower
    bound. As coded, `rel` is ≥ 0.0197 for any input because of the Dirichlet tail radius (item 2), so K1c passes
    whatever the sign. With `.lower()` the test is genuine: 0.345 at s = 2, 1.156 at s = 2+3i (`t2.py`).

18. **GAP — `rel()` and NaN, line 89–91.** If `b` contains 0, `abs(a-b)/abs(b)` is `nan`, `float` gives `nan`, and
    `max([1e-30, nan])` returns `1e-30` (measured) while `max([nan, 1e-30])` returns `nan`: an undecided point that
    is not first in the list is silently dropped. Not reachable at T = 12 (Λ is not within 1e-114 of 0 at the 7
    points) but it is a vacuous-pass path; test each point separately and require a finite value.

19. **Smaller points.**
    - WORDING/ERROR by one index — Dirichlet tail, line 87: Σ_{n≥N} 2 n^(1/2−σ) ≤ 2 (N−1)^(3/2−σ)/(σ−3/2), not with
      N (the sum is strictly larger than the integral from N). Relative effect 1/(2N); control only.
    - OK — `Lam` range: for −1 ≤ Re s ≤ 2 and y ≥ 1, |y^(s−1)| + |y^(−s)| ≤ 2y, tail ≤ Σ_{n>M} 4√n e^(−cn)(1/(cn) +
      1/(cn)²) ≤ `GT`. Points used have Re s ∈ {−1/4, 1/2, 1, 3/2, 2}: inside.
    - OK — K1a direction: an upper bound below 1e-20 certifies agreement. It is the control that sees `drop_a2` and
      `wrong_sign_C1` (`Lam` uses `AC`, not `acm`).
    - GAP — exit code with a mutant, line 151: any failing check counts as "detected", including one unrelated to the
      mutant. With item 2, every mutant run exits 0 because K1b fails anyway: the mutant controls are currently
      vacuous. Record which check is expected to fail for each mutant and test that one. A crash (item 1) or an
      unknown mutant name gives exit 1, which is the conservative side.
    - WORDING — provenance: `guard_as_run_T12.py.txt` is not the reviewed file (it has a `no_series_tail` mutant, no
      `skip_top`, fixed K). For MUT = "" and default K the two are functionally identical; the mutant lists differ.
    - OK — `fact()` (line 49) is unused; `hasattr(arb, "fac")` is True. `coeffs` matches a(1..8) and the exact script.

## E. `TauMod23.lean` (read only; producer's log `out3.txt`: rc = 0, axioms propext, Classical.choice, Quot.sound)

20. **OK — `tau_congr_eta_mod23` is a real, non-vacuous statement.** ∀ N n, 23 ∣ coeff_n(P_N^24) − coeff_n(P_N ·
    expand 23 P_N) over ℤ, no hypothesis. Proof route is the right one: over ZMod 23, `ZMod.expand_card` gives
    P^23 = expand 23 P, so P^24 = P · P(X^23) as polynomials; then map ℤ → ZMod 23 coefficientwise. `expand R 23 (P
    R N)` is ∏(1 − X^(23k)), so `etaT` is what the docstring says. For N < n the statement is true but says nothing
    about τ; that is harmless.

21. **GAP — the identification with τ and a is asserted in the header comment, not proved.** No definition of τ(n),
    of a(n), of Δ or of an infinite product appears in the file. What is proved (`coeff_stable_pow`,
    `coeff_stable_eta`) is that the coefficient of X^n does not depend on N ≥ n; that makes "τ(n+1) := coeff_n of
    (P N)^24, any N ≥ n" well defined and equal to the coefficient of the formal product ∏(1−X^k)^24, which is the
    standard definition of τ. So the reading "τ(n+1) ≡ a(n+1) mod 23" is correct provided τ and a are DEFINED by the
    products. It is not a statement about Mathlib's modular discriminant or about a `PowerSeries` product, and the
    final corollary is not stated. Suggested: `def tau (n) := (deltaT ℤ n).coeff n`, `def a (n) := (etaT ℤ n).coeff
    n`, `theorem tau_congr (n) : (23:ℤ) ∣ tau n − a n := tau_congr_eta_mod23 n n`, plus the two lemmas "= coeff for
    every N ≥ n". Index shift (coefficient n ↔ τ(n+1)) is stated correctly in the comment.

22. **GAP — no numerical anchor in Lean.** Nothing ties `deltaT` to −24, 252, … The only anchor is the assert of
    `s3_23_exact.py` line 34 (a different code path: Jacobi's identity). Acceptable if said so.

23. **WORDING.** Header title "Delta = eta(z) eta(23 z) modulo 23" is fine; the attribution (Ramanujan's congruence
    in Wilton's form) should carry a reference in the paper. The stability lemmas read correctly: X^(N+1) ∣ P_M − P_N
    by induction, then (a−b) ∣ a^24 − b^24, and for `etaT` the split (P_M − P_N)·E_M + P_N·(E_M − E_N) with X^(23(N+1))
    dividing E_M − E_N. I did not recompile; `out3.txt` line numbers (warning at 68:61) match the present file.

## F. `s3_23_exact.py`

24. **OK — splitting-law check is sound.** For χ(p) = −1 it requires a(p) = 0, p ∉ F1 and p ∉ F2∖F1; for χ(p) = +1
    it requires a(p) = 2 if p ∈ F1, and otherwise a(p) = −1 and p ∈ F2. An incomplete enumeration cannot produce a
    false pass for split primes (a missing value makes a mismatch, as the first run shows: 33 failures from p = 3613
    on, exactly where 23y²/8 with |y| ≥ 35 starts). Small leniency: a prime in F1 ∩ F2, or an inert prime in F2 ∩ F1,
    is not flagged; both are impossible, but the code does not test disjointness. χ: Legendre (p/23) equals (−23/p)
    for odd p by reciprocity, and for p = 2 both are +1 (−23 ≡ 1 mod 8; 23 ≡ 7 mod 8). OK.

25. **OK — enumeration bounds.** x²+xy+6y² = (x+y/2)² + 23y²/4 < N gives y² < 4N/23 and |x| < √N + |y|/2;
    2x²+xy+3y² = 2(x+y/4)² + 23y²/8 < N gives y² < 8N/23 and |x| < √(N/2) + |y|/4. `ymax = isqrt(8N//23) + 2` and
    `xmax = isqrt(N) + ymax + 2` cover both.

26. **OK with two remarks — controls.** Each mutant is seen for the intended reason: a(59)+23 (59 = 5²+5·2+6·2², so
    a(59) = 2 → 25) is invisible to the congruence and seen by the three exact checks; τ(100)+1 is seen by the
    congruence only; a(2) = 0 by all four. (`m3[3] = −1` is a no-op, a(3) is already −1.)
    - GAP: `ok_ctl` asks only for "some failure > 0", not "more than the main run". In the first run the controls
      would have counted the 33 baseline failures. It is safe only because `ok` also requires `ok_main` (all zero).
    - WORDING: check (4) tests coprime multiplicativity only for m, n < 200 (and prime powers fully), not "for
      1 ≤ n < N" as the docstring suggests; check (2) is silently skipped for N > 20000 and `None` counts as a pass.
    - `exact_6000.json` is consistent: 783 primes below 6000, 123 + 396 + 263 = 782 = 783 − 1 (p = 23), close to the
      densities 1/6, 1/2, 1/3.

## Not checked

- No run of `s3_23_guard.py`; the argument-principle, K3, K4 and sign-change stages have not been executed by me
  (and, because of item 1, by nobody in this form). No certified zero count is confirmed here.
- Rigour of `acb.integral` itself (Arb's Petras algorithm) and of `acb_poly` composition/evaluation: trusted.
- The theorem behind |a(n)| ≤ d(n) (item 8): recalled, not re-proved; checked numerically for n < 3000 only.
- Lean: not compiled, not re-elaborated; `out3.txt` taken as the producer's log. `ZMod.expand_card` signature
  taken from the fact that the file is reported to compile.
- `s3_23_exact.py` was not re-run; `exact_6000.json` was read only.
- Whether 400 bits and K = 330 are enough for the segment tests to resolve at T = 12 (performance, not soundness).
- The first zero 5.1156833288 agrees with my memory of the tabulated value; not looked up.
