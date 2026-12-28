# Support · CP-193 next field: an archimedean guard for the S₃ channel of conductor 23, computed from the form, and Ramanujan's congruence modulo 23 in Lean

Contributed under CC BY 4.0. Base: upstream `main` at `ffdfb5a7`. Master-plan ID: **CP-193** ("Keep guard generation and order readout separate in the next field"). This directory supplies **the guard only** for one nonabelian field; **the compact order readout is not done here** (see Limits). No existing file is touched.

## The object

Let K be the splitting field of x³ − x − 1 (group S₃, discriminant of the cubic field −23) and ρ its irreducible 2-dimensional representation, of conductor 23 and determinant χ = (−23/·). Its L-function is the L-function of the weight-one form
f(z) = η(z)η(23z) = Σ a(n) qⁿ = q ∏ (1 − qᵏ)(1 − q²³ᵏ).
**Known** (Hecke; Serre, *Modular forms of weight one and Galois representations*, 1977; LMFDB labels 23.1.b.a, 2.23.3t2.b.a, L-function 2-23-23.22-c0-0-0). See also [Serre, *On a Theorem of Jordan*, §5.3 and Note 5.3](https://www.math.mcgill.ca/goren/SeminarOnCohomology/Serre.pdf). That identification is cited, not re-proved; what is checked here about it is listed below.

Why this field: it is the smallest nonabelian conductor, the channel is one explicit eta product, and it is tied to Δ by a congruence that Ramanujan stated in his unpublished manuscript and Wilton proved (J. R. Wilton, *Congruence properties of Ramanujan's function τ(n)*, Proc. London Math. Soc. 31 (1930), 1–10; [original §3, equation (3.2)](https://gaetan.chenevier.perso.math.cnrs.fr/GT/wilton.pdf#page=4), independently located during maintainer audit): τ(n) ≡ a(n) (mod 23).

## Results and status

| # | Statement | Status |
|---|---|---|
| R1 | τ(n) ≡ a(n) (mod 23) for every n, with τ and a **defined by the products** q∏(1−qᵏ)²⁴ and q∏(1−qᵏ)(1−q²³ᵏ) | **Known** (Wilton 1930); formalised here: `TauMod23.tau_congr_a23`, Lean kernel, standard axioms |
| R2 | For 1 ≤ n < 6000, exact integers: R1; a(p) = (number of roots of x³ − x − 1 mod p) − 1 for primes p ≠ 23; a(p) = 0 / 2 / −1 according to p non-residue mod 23 / p = x² + xy + 6y² / p = 2x² + xy + 3y²; the Hecke relations of the Euler factor 1 − a(p)T + χ(p)T² and coprime multiplicativity (2 ≤ m,n < 200 and mn < 6000) | **Experimental** (finite exact check of **Known** statements) |
| R3 | Λ(s) = (√23/2π)ˢ Γ(s) L(s, f) has exactly **10** zeros, with multiplicity, in \|Re s − ½\| ≤ 1, \|Im s\| ≤ 12; all are simple and on Re s = ½; their positive ordinates lie in the five rational brackets in the guard record; no zero on the boundary of the box | **Proved here** by a ball-arithmetic computation (python-flint/Arb), given the cited modularity facts of "What R3 rests on"; author’s same-family first filter and a separate maintainer audit; see [maintainer verification](MAINTAINER-AUDIT.md) |

Brackets of the positive ordinates (exact rationals in `out/guard_T12.txt`, width 2⁻³⁰/20): 5.11568333, 7.15926229, 8.88139657, 10.28202740, 11.43003635. No zero table is imported by the guard. Comparison made afterwards and disclosed: the LMFDB page of 2-23-23.22-c0-0-0 lists 5.115683328…, 7.159262290…, 8.881396573…, 10.282027400…, 11.430036353… (and the next one at 12.934…, outside the box); that page was read while the guard was running, before its count was known to us.

## What R3 rests on

With c = 2π/√23 and φ(y) = Σ a(n) e^(−cny) = f(iy/√23), the relation η(−1/z) = √(z/i) η(z) gives φ(1/y) = yφ(y), hence
F(z) := Λ(½ + z) = ∫₀^∞ W(x) · 2cosh(zx) dx, W(x) = φ(eˣ) e^(x/2),
so F is entire, even, real on both axes, F(z) = Σ C_k z^(2k) with C_k = (2/(2k)!) ∫₀^∞ W(x) x^(2k) dx. Used and **cited, not proved here**: the transformation law of η, and that Λ so defined is the completed L-function of ρ (only needed to call the zeros "zeros of the Artin L-function"; R3 as a statement about the Mellin transform of η(z)η(23z) does not need it).

The script certifies: balls for C₀…C₃₃₀ (rigorous quadrature `acb.integral` on [0, 7], plus explicit bounds for x > 7 and for the terms n > 200); the series tail Σ_{k>330} |C_k| R^(2k) ≤ 1.94·10⁻⁹¹ on |z| ≤ R = √146 + 1; the count by the argument principle on a quarter contour (evenness and reality give the rest), each segment being accepted only when the image of the whole segment, divided by the value at its start, is certified in the open right half-plane (Taylor shift of the polynomial at the midpoint; 210 segments); the signs of F(it) on a grid of step 1/20 and by bisection. The inequalities behind the bounds are in the docstring: |a(n)| ≤ 2√n (counting pairs of generalised pentagonal numbers), |φ(y)| ≤ 4e^(−cy) for y ≥ 1, eˣ ≥ 1 + x + x²/2.

Controls, all in the same run (`out/guard_T12.txt`): K1a the power series equals the incomplete-gamma formula at 7 points (relative difference ≤ 3.7·10⁻⁶⁹); K1b that formula equals the Dirichlet series at Re s = 3 (≤ 1.7·10⁻⁷, the Dirichlet tail); K1c the wrong sign of the functional equation is rejected (certified lower bound 0.148); K3 a box inside Re s > 1 has winding 0; K4 a planted zero is counted. Mutants (`out/mutant_*.txt`, run at T = 6, K = 150, each must be caught by the check meant for it): one coefficient of the form removed in the moment path → K1a fails; C₁ with the wrong sign → K1a fails; top edge of the contour left out → the count is not an integer (2.84…).

## Reproduce

- **Lean**: `v4.34.0-rc2`, Mathlib `85e3a25e`. `lean -DautoImplicit=false TauMod23.lean` with the Mathlib build on `LEAN_PATH` (no lakefile, as in `computations/formal`). Output in `compile_output.txt`: rc 0, three deprecation warnings, and
  `'TauMod23.tau_congr_a23' depends on axioms: [propext, Classical.choice, Quot.sound]` (same three for the six other printed theorems). Anchors against a vacuous definition: `tau_one : tau 1 = 1`, `a23_one : a23 1 = 1`.
- **Exact check**: `python3 -I s3_23_exact.py 6000 > out/exact_6000.json` (standard library, integers only; rc 0). Three planted errors are detected. Counts for the 782 primes p < 6000, p ≠ 23: a(p) = 2, 0, −1 for 123, 396, 263 primes.
- **Guard**: `PY=<python with python-flint 0.9.0> ./run_guard.sh` (precision 400 bits; the original author’s main run took 520 s on a shared core). The adapted wrapper fails if any main or mutation check fails and writes each return code to `out/run_guard_rc.txt`. The committed `out/` and `log/` files are original author records unless explicitly named as maintainer replays. The displayed decimal ordinates are for orientation only; use the exact rational brackets in the output.

## Limits (stated, not hidden)

- **No readout.** The compact prime-power statistic of the quadratic benchmark (its bands, transfer and leakage budget) is not carried over to this field. What is supplied is the guard hypothesis: the complete divisor of Λ in the box, with simplicity, and the order of the certified zeros within that box. The local data a readout would use (tr ρ(Frob_p^j) from 1 − a(p)T + χ(p)T²) are checked only through the Hecke relations of R2.
- **R1 in Lean is about the two products.** `tau` and `a23` are defined in the file as coefficients of finite truncations (shown independent of the truncation); they are not linked to Mathlib's modular discriminant, and nothing about weight-one forms, η as a function, or the Artin representation is formalised. The Lean anchors are n = 1 only; τ(2…7) and a(2…8) are asserted in the Python script.
- **R2 is a finite check**, n < 6000; multiplicativity in the submitted script for coprime 2 ≤ m,n < 200 with mn < 6000. The CLI requires 101 ≤ N ≤ 20,000 so the fixed mutations and cubic root-count checks both run.
- **R3 trusts** Arb's `acb.integral`, `acb_poly` and incomplete gamma (the latter only in the controls), and the cited η transformation law. The box is |Im s| ≤ 12; nothing is claimed above it.
- **Attribution and review.** Contributed by Xavier Callens (SocrateAI Lab), with AI assistance (Claude, Anthropic), under CC BY 4.0. A second instance of the same model reviewed the bounds and the code before the final run (`log/first_filter_review.md`, copied unchanged except machine paths replaced by `$WORK`, `$PY`); it found two blocking programming errors, a radius that underflowed to zero, a control that passed vacuously and a mutant exit rule that was too weak, all corrected before the run reported here. That original reviewer did not run the guard. The separate maintainer audit and replay are recorded in [MAINTAINER-AUDIT.md](MAINTAINER-AUDIT.md).
- `log/` keeps the failed runs: an enumeration range that was too short in the splitting-law check (33 spurious failures), a type error, a control with an unreachable tolerance, and the short test made before the review fixes.
