# CP-117, inequality (9): how sharp is the constant 24?

Supporting verification for [CP117-P §4](../../intrinsic-comparison/harmonic-projection.md) and its
[rational certificate](../../../computations/CP-117/check.py). Nothing in `computations/CP-117/` or in the note is modified.
Baseline read: `main` at `3cc1850e` (27 December 2026); `computations/CP-117/check.py` and the note are unchanged since `d743baab`.

Contributed by Xavier Callens (SocrateAI Lab), with AI assistance (Claude Code wrote the script and this text; the author
reviewed them). Licence: CC BY 4.0.

## Statement

Inequality (9) of the note reads `24 G(a) <= C(F(a), 0)` for `a >= 0`. Write `(9_K)` for the same inequality with `K` in place
of 24. Two facts are established here, both in exact rational arithmetic:

1. **`(9_K)` holds for `K = 24.22`.** The certificate of `check.py`, re-implemented with the constant as a parameter and no
   other change (same Taylor bounds, same rounding, same bisection), closes for `K = 24.22` on 485 intervals. By the argument
   of the note, its result then holds for `log M <= 24.22`; the same 48-term partial sum of the exponential series gives
   `e^24.22 > 33 007 047 082` (the original line gives `e^24 > 26 488 845 889`, asserted as `> 26 000 000 000`).
2. **`(9_K)` fails for `K = 24.24`.** At the rational point `a0 = 933/1000`, two-sided bounds give
   `G(a0) >= 0.118307831349829` and `C(F(a0), 0) <= 2.867779497368334`, and `24.24 x 0.118307831349829 > 2.867779497368334`.

So the best constant in (9) lies in `[24.22, 24.24)`: the constant 24 of the note is within one per cent of what any
argument resting on (9) can give.

## The certificate with K in place of 24 (Part A)

| K | result | intervals |
|---|---|---|
| 24 | closes | 108 (the count of `computations/CP-117/output.txt`) |
| 24.1 | closes | 136 |
| 24.2 | closes | 281 |
| 24.21 | closes | 342 |
| 24.22 | closes | 485 |
| 24.23 | does not close | bisection exhausted near a = 0.925601 |
| 24.24, 24.25, 24.29, 24.30, 24.31 | do not close | see `sharpness_output.txt` |
| 30 | does not close | negative control |

A certificate that does not close proves nothing about the inequality, because its bounds are one-sided. At `K = 24.23` this
is visible: where the bisection stops, the certificate's own bounds give a quotient of 24.229993, while the two-sided bounds
of Part B at the same point give 24.242386. `(9_K)` is therefore still true there; whether it holds for every `a` when
`24.22 < K < 24.24` is not decided here.

## The point a0 (Part B)

`G(a) = min(1/2 - u, u - R(a))` with `u = F(a)` and `R(a) = 2 sum_{j>=2} (-1)^j F(ja)`; `C(u, 0) = 2H(u) + 2 log 2 + (1-u) H(1/(2(1-u)))`.

| quantity at a0 = 0.933 | lower bound | upper bound | width |
|---|---|---|---|
| u = F(a0) | 0.175409984168834 | 0.175409984176971 | < 1e-11 |
| R(a0) | 0.057102152626438 | 0.057102152819005 | < 2e-10 |
| G(a0) | 0.118307831349829 | 0.118307831550532 | < 3e-10 |
| C(u, 0) | 2.867779497335561 | 2.867779497368334 | < 4e-11 |
| C(u, 0)/G(a0) | 24.239980225 | 24.239980267 | |

How each bound is obtained (the inequalities of `check.py`, with the missing direction added):

- **F.** The Taylor series of `int_0^x exp(-t^2/2) dt` alternates and its terms decrease from index `x^2/2` on, so two
  consecutive partial sums enclose it. `check.py` stops at 55 terms and at `x = 4`; here the number of terms grows with `x`,
  because `R(a0)` needs `F` up to `7 a0 = 6.531`. The constants `0.39894228040 < 1/sqrt(2 pi) < 0.39894228041` are those of
  `check.py`, re-checked with Machin's formula.
- **R.** The series is alternating with terms decreasing to zero and a positive first term. A partial sum ending on an even
  index (here `j = 6`) is an upper bound; one ending on an odd index (`j = 7`) is a lower bound. `check.py` uses the second
  kind only, which is what an upper bound of `G` needs; the lower bound of `G` needs the first kind.
- **-log.** `-log x = 2 sum r^(2j+1)/(2j+1)` with `r = (1-x)/(1+x)`: the partial sum is a lower bound (as in `check.py`), and
  adding `2 r^(2J+1)/((2J+1)(1-r^2))` gives an upper bound.
- **C.** For `u < 1/2`, `H(u)` increases with `u`, and `v = 1/(2(1-u))` lies in `(1/2, 1)` and increases with `u`, so `H(v)`
  decreases with `u`. The upper bound of `C` takes each of the three terms at the favourable end of the enclosure of `u`.

The last step, `606 x 118307831349829 > 25 x 2867779497368334`, is replayed in the Lean 4 kernel in `FinalComparison.lean`
(core Lean, no Mathlib, `decide`, no axioms; output in `lean_output.txt`). Only that comparison of integers is formalised.
That the two integers bound `G(a0)` and `C(F(a0), 0)` rests on the script and on the four items above.

## Controls

- Positive: `K = 24` closes on exactly 108 intervals, the count printed by the original certificate.
- Negative: `K = 30` does not close.
- Non-vacuity: at `a0` every enclosure is narrower than 1e-6 (observed: below 3e-10).
- Monotone grid: every `K` tried up to 24.22 closes and every `K` tried from 24.23 on does not.

## Limits

- This concerns inequality (9) only. Section 5 of the note describes another route to every modulus; nothing here bears on it.
- Part A is a re-implementation, not a run of `check.py`. Its agreement with the original is tested only through the count
  of 108 intervals at `K = 24`.
- The monotonicity of the entropy used for the upper bound of `C` and the alternating-series argument are standard facts
  stated in prose; they are not formalised.
- No statement is made about the mathematical reach of the note beyond: the constant of (9) lies between 24.22 and 24.24.
- The column of timings in the output depends on the machine; the rest of the output is deterministic.
- Checked by the producing model family only (script re-run on the baseline above; output identical apart from the timings).
  No independent review has been made.

## Reproduce

```
python3 sharpness.py > sharpness_output.txt     # standard library only; Python 3.14.4 here; about 1 to 4 minutes
lean FinalComparison.lean                        # optional; Lean 4.33.1 here
sha256sum -c SHA256SUMS
```
