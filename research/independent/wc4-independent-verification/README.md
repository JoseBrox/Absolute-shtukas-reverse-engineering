# Independent verification of WC4 (χ₄ window certificate) and of the conductor-43 numeric inputs

**Master-plan ID:** F0.8 (window spectral certificates). **Base commit:** `d430b32ae6e1bea3933073b8949045a11bb3282b`.
**Status:** independent *verification* of existing statements; no new theorem, no status change requested.
**Provenance:** prepared on 18 December 2026 by a language model (Claude, Anthropic) for SocrateAI Lab; not reviewed
by a human mathematician. Original material, CC BY 4.0.

## Scope

1. [WC4](../../../manuscript/28-window-spectral-certificates.md) (the odd character modulo four, support length
   L ≤ 4/5): the four numerical claims are re-derived with rigorous ball arithmetic, by code written without
   reusing `computations/check_chi4_window.py`, and part of its exact arithmetic is checked by the Lean kernel (§2).
2. [Chapter 39](../../../manuscript/39-spectral-shift-energy.md) (χ₄₃, L = 3/2): the twelve elementary numeric
   inputs and the final rational value are re-checked with ball arithmetic.

Not covered: the analytic steps of either chapter (the digamma series S ≥ s, monotonicity of S, the
Fourier/Cauchy–Schwarz step, the shift radii and the gamma-integral lower bound of Chapter 39). They are read as
hypotheses here. Nothing in this directory bears on the absolute-shtuka definitions.

## 1. WC4 with ball arithmetic — `verify_chi4_arb.py`

Dependencies: Python 3.14, python-flint 0.9.0 (Arb), 200-bit precision. Run from anywhere:
`python3 verify_chi4_arb.py` (about 1 s). Output of the run of 18 December 2026:

```text
S(0) = [-0.84429640451598172494 +/- 4.16e-21] | claimed > -17/20: True
root of S = 1 in [ [4.27966823120719 +/- 3.33e-15] , [4.27966823120719 +/- 3.33e-15] ]  (claimed support within [-5, 5]: True )
A1 = [1.10602869756111 +/- 2.56e-15] | claimed < 23/20: True
certificate at L = 4/5: Q >= (1 - L A1) ||f||^2 with 1 - L A1 = [0.115177041951 +/- 1.15e-13] | claimed > 2/25: True
same method at L = log 3 (last length without prime terms): [-0.215096718760 +/- 2.17e-13] | positive: False
```

Here S(y) = log(4/π) + Re ψ(3/4 + iy/2) and A₁ = (1/π)∫₀^{y₀}(1 − S), y₀ the root of S = 1; the integral is enclosed
by `acb.integral`. All four claims of WC4 hold. Negative control `python3 verify_chi4_arb.py --wrong` (gamma shift
1/4 instead of 3/4): S(0) becomes −3.986 and the mass 1.606, so three of the four claims are reported False (the
support claim stays True) and the script exits with code 1.

Two remarks, neither a correction:
- with the true mass and the plateau β = 1 of WC4, the same mass argument gives a positive constant for every
  L < 1/A₁ = 0.90413…; at L = 1, the length of the χ₄ matrix certificate of Chapter 33, the constant is
  1 − A₁ = −0.1060, so it does not compete with that certificate (other values of β were not examined by us; the
  second verifier estimates a reach of about 0.933 when β varies, still below 1);
- at L = 4/5 the constant is 0.1152 (WC4 states the weaker 2/25).

## 2. Rational core of WC4 in Lean — `Chi4WindowCore.lean`

Toolchain: Lean `v4.34.0-rc2`, Mathlib revision `85e3a25e006c35636f0e53b0e9296caca2685bc0`. The file (19 theorems, 2 definitions)
compiles with rc 0 in 20 to 30 s after the Mathlib import, and ends with one `#print axioms` per theorem. Each of the 19
lines reads `depends on axioms: [propext, Classical.choice, Quot.sound]`; for example:

```text
'SocrateAI.Chi4Window.s_five' depends on axioms: [propext, Classical.choice, Quot.sound]
'SocrateAI.Chi4Window.chi4_window_constant' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Kernel-checked in the first version: (1) s(5) > 1; (2) (1/(20·157/50))·Σ_{j<100}(1 − s(j/20))₊ < 23/20, by `decide +kernel` on exact
rationals; (3) 1 − (4/5)(23/20) = 2/25; and the implication "A₁ ≤ that Riemann sum ⇒ 2/25 < 1 − (4/5)A₁".
No `sorry`, no `native_decide`, no added axiom.

Added after the second verification (15 further theorems). The lemmas on s are stated for rational y, and they are
proved next to the final statement, not used by it: `chi4_window_constant` depends only on `mass_bound`,
`riemann_nonneg` and `pi_gt`.

| Declaration | Statement |
|---|---|
| `s_neg`, `term_mono`, `s_mono` | on ℚ: s is even, and nondecreasing on y ≥ 0 |
| `one_lt_s_of_five_le_abs` | on ℚ: 1 < s(y) whenever \|y\| ≥ 5 (with S ≥ s and continuity, the support claim of WC4) |
| `s_grid_88`, `s_grid_89`, `riemann_term_zero` | s(88/20) < 1 < s(89/20); the terms j ≥ 89 of the Riemann sum vanish |
| `riemann_nonneg`, `pi_gt` | the Riemann sum is ≥ 0; 157/50 < π, from Mathlib's `Real.pi_gt_d2` |
| `chi4_window_constant` | for the real π: if 0 ≤ A₁ ≤ riemann/(20π) and L ≤ 4/5 then 2/25 < 1 − L·A₁ |
| `chi43_combination`, `chi43_gt_eighth` | the rational combination of Chapter 39 equals 57361/433000 > 1/8 |
| `chi43_half_pi`, `chi43_log_two`, `chi43_sqrt_three` | π/2 > 157/100; 1/2 < log 2 < 347/500; √3 > 433/250 (from Mathlib) |

What remains outside Lean: S ≥ s (the digamma series); that the mass (1/2π)∫(1 − S)₊ is at most the left Riemann
sum of (1 − s)₊ divided by 20π (evenness, S ≥ s, monotonicity of s on the reals, and the Riemann-sum inequality for a
decreasing function) — these two are the hypotheses on `A1`; and the Fourier/Cauchy–Schwarz step. For Chapter 39 the
other eight numeric inputs (log 3 twice, log 5, log 43, log π, γ, the two exponentials) and the whole analytic argument are not in Lean.

**Limits.** The file is still a check of arithmetic, not a formalisation of WC4: the hypotheses on `A1` *are* the
analytic content, and nothing in Lean forces `riemann` to be the right sum (a file with an empty sum also compiles). The file was compiled directly with `lean` against prebuilt Mathlib oleans, not through `lake build`, and
it was **not** replayed with `leanchecker`/`lean4checker`.

Mutants of the first version of the Lean file (each compiled separately; a later reviewer re-applied them to the
present file with the same outcome; in all it compiled twenty false-statement mutants, all rejected):

| Mutant | Result |
|---|---|
| mass bound 23/20 → 11/10 | rejected (`decide` fails) |
| s(5) > 1 → s(4) > 1 | rejected |
| constant −17/20 → −18/20 in s | rejected (the mass bound fails; in the present file `s_grid_89` fails too) |
| final constant with 4/5 → 9/10 | rejected |
| Riemann sum over 99 points instead of 100 | **accepted** |

The last line needs care. Since s(88/20) < 1 < s(89/20), the terms (1 − s(j/20))₊ vanish for j ≥ 89: the 99-point
sum is *equal* to the 100-point sum, so this mutant changes nothing (an earlier version of this README wrongly said
the sum was smaller; the second verifier corrected it). The real limit is shown by the second verifier's mutant D:
an empty sum together with a bound above π is also accepted, because `chi4_window_positive` is not formally tied to
`s_five`, to the coverage of [0, 5] by the grid, or to π > 157/50. All of that sits in the hypothesis `hA`.

## 3. Chapter 39, conductor 43 — `verify_chi43_arb.py`

`python3 computations/check_shift_bound.py` at the base commit prints
`Exact lower bound: 57361/433000 > 1/8 for chi_43 at L=3/2.` (reproduced). Independently,
`python3 verify_chi43_arb.py` (python-flint, 200 bits) confirms each of the twelve numeric inputs
(the bounds on log 2, log 3, log 5, log 43, log π, γ, √3, π/2, e^{−9/8}, e^{−9/4}) and that the rational combination
equals 57361/433000 = 0.132473… > 1/8 (the identity is tested in exact rational arithmetic). With the true constants the same expression is 0.143305606567…, a margin of
0.0183 over 1/8. Negative control `--wrong` (the prime 5 wrongly placed inside the window): reported NOT OK.

## Second verification

A second model family (Gemini 4 Carbon, Google Antigravity CLI) audited this directory at commit `9e3cd08` with a
brief asking it to refute: verdict `accept_with_notes`. Its report, scripts and raw outputs are in
[`second-verification/`](second-verification/REPORT.md), unchanged since it wrote them (the report therefore describes
the first version of this README and of the Lean file, not the present one).
It reproduced every number, recomputed them with mpmath and exact fractions, and found two factual errors in this
README, an inexact equality test and overstated docstrings; all are corrected in the present version. Both
scripts now exit with code 1 when a check fails. Same machine as the first run; no human review yet.

## Review of the additions

The second verifier's quota ran out before it could audit the additions. They were reviewed instead by a second
instance of the *same* model family as the producer (Claude), with a brief to refute: verdict `accept_with_notes`,
report in [`second-verification/extension/`](second-verification/extension/REPORT_extension_first_filter.md). It found
no false mathematical statement and nine inaccuracies of description (a wrong count of declarations, a stale header,
"tied together" overstated, rational versus real y, eight inputs not nine, an exact test that did not test the
printed value); all are corrected here. A same-family review is a first filter, not an independent audit.

## Remaining gaps

- Of the elementary bounds of `computations/check_chi4_window.py`, only π > 157/50 is in the Lean file; γ < 29/50,
  log(2π) < 46/25 and log 3 > 4/5 are not.

- No formalisation of the analytic inputs of WC4 or of Chapter 39.
- No `leanchecker` replay; no `lake` project (a `lakefile` pinning the revision above would be the natural next step).
- The ball-arithmetic runs were made on one machine.
