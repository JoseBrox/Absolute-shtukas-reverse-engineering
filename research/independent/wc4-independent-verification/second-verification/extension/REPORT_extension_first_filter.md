# First-filter verification of the extension (Lean additions, README, two scripts)

**Verdict: `accept_with_notes`.**

**Who wrote this.** Claude (Anthropic), run as an independent verifier that wrote none of the reviewed material.
This is the **same model family as the producer**, so it is a first filter only; a cross-family audit is still
needed. No human has reviewed this report. Date: 18 December 2026.

**Object.** `git diff 9e3cd08 HEAD -- research/independent/wc4-independent-verification/` (excluding
`second-verification/`), at HEAD `f90b678`: the 15 Lean declarations added to `Chi4WindowCore.lean`, its rewritten
docstrings and header, `README.md`, `verify_chi4_arb.py`, `verify_chi43_arb.py`. The earlier audit
(`second-verification/REPORT.md`) was not redone.

**Summary.** Everything compiles and every stated number reproduces. No false mathematical statement was found in
the Lean file, and all 20 false-statement mutants are rejected. The notes are about the *description*: one count
is wrong (N1), the quoted `#print axioms` output is stale (N2), "tied together" overstates what the final theorem
uses (N3), the remaining hypothesis is described with the wrong function and the Lean lemmas are over ℚ only (N4),
the Lean header contradicts itself about π (N5), and "nine" inputs should be eight (N6).

## 1. Compilation

Command (run from `$HOME/SocrateAI-Scientific-FrustratedOptimality`):

```
flock /mnt/data/xdev-cache/leech-olean/lean.lock taskset -c 2,3 nice -n 19 timeout 900 \
  $HOME/SocrateAI-Scientific-FrustratedOptimality/lean/lc_leech.sh <worktree>/research/independent/wc4-independent-verification/Chi4WindowCore.lean
```

Result (`ff_compile_output.txt`): `rc=0 seconds=29`, exit 0, no warning, no error. Lean v4.34.0-rc2; the Mathlib
checkout behind the oleans is at `85e3a25e006c35636f0e53b0e9296caca2685bc0` (`git rev-parse HEAD`). All 17
`#print axioms` lines read `[propext, Classical.choice, Quot.sound]`.

Counts in the file (159 lines): **19 theorems, 2 definitions (`s`, `riemann`), 17 `#print axioms` lines.**
`term_mono` and `riemann_nonneg` have no `#print axioms` line. I printed them in a copy
(`M00_control_unmutated_plus_probes`, rc 0): both depend on the same three axioms, as do `s` and `riemann`.
`grep` finds no `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by` or `set_option`.

## 2. Adequacy of each new declaration

| Declaration | Statement in Lean | Matches README table / manuscript? |
|---|---|---|
| `s_neg` | `s (-y) = s y`, y ∈ ℚ | Yes ("s is even"), for rational y. |
| `term_mono` | for c > 0, 0 ≤ t ≤ u: t/(c(c²+t)) ≤ u/(c(c²+u)) | Helper, not in the README table. Correct. |
| `s_mono` | 0 ≤ x ≤ y ⟹ s x ≤ s y, x, y ∈ ℚ | Yes, for rational arguments only (N4). `0 ≤ x` is necessary (probe `s_mono_needs_nonneg`, kernel-checked). |
| `one_lt_s_of_five_le_abs` | 5 ≤ \|y\| ⟹ 1 < s y, y ∈ ℚ | Yes, rational y only. **Free-standing**: used by no other theorem. |
| `s_grid_89`, `s_grid_88` | 1 < s(89/20); s(88/20) < 1 | Yes. Values: s(88/20) = 0.99968…, s(89/20) = 1.01053… (exact fractions). |
| `riemann_term_zero` | 89 ≤ j ⟹ max 0 (1 − s(j/20)) = 0 | Yes. **Free-standing**: it is about the summand expression; no theorem links it to `riemann`. |
| `riemann_nonneg` | 0 ≤ riemann | Helper, not in the README table. Used by `chi4_window_constant`. |
| `pi_gt` | 157/50 < π | Yes; this is the bound `pi_lo > 157/50` of `check_chi4_window.py`. |
| `chi4_window_constant` | 0 ≤ A1, A1 ≤ riemann/(20π), L ≤ 4/5 ⟹ 2/25 < 1 − L·A1 | Yes, honestly described. See below. |
| `chi43_combination` | the rational expression = 57361/433000 | Matches `check_shift_bound.py` lines 49–52 term by term: baseline 94/25 − 573/500 − 29/50 + 157/100 − 3·347/500; gamma 2/3·(81/250 + 21/200); prime 3/2·347/500 + (1099/1000)/(433/250). |
| `chi43_gt_eighth` | 1/8 < 57361/433000 | Matches line 53. |
| `chi43_half_pi` | 157/100 < π/2 | Matches line 42 (`> 157/50` for π) and the manuscript. |
| `chi43_log_two` | 1/2 < log 2 ∧ log 2 < 347/500 | Matches lines 31 and 35; the script's `log 2 < 3/4` follows since 347/500 < 3/4. |
| `chi43_sqrt_three` | 433/250 < √3 | Matches line 46 (`(433/250)² < 3`). |

**`chi4_window_constant`.** The WC4 argument does deliver exactly its hypothesis `hA`: A₁ = (1/2π)∫_ℝ(1 − S)₊;
S ≥ s gives (1 − S)₊ ≤ (1 − s)₊; s is even, so the integral is 2∫₀^∞; s > 1 beyond 5 cuts it to [0, 5]; (1 − s)₊
is decreasing there, so ∫₀⁵ ≤ (1/20)Σ_{j<100}(1 − s(j/20))₊. Hence A₁ ≤ riemann/(20π). The manuscript's display
has 157/50 in place of π, which is weaker. `0 ≤ A1` is true of the real mass. `L` has no lower bound; that is
harmless (for L < 0 the conclusion holds) and it is exactly why `hA0` is needed: the statement without `hA0` is
false (probe `hA0_needed`, kernel-checked, A1 = L = −2). The hypotheses are not vacuous: 37/20 ≤ riemann and
65 ≤ riemann are kernel-checked (riemann = 71.5513…, riemann/(20π) = 1.13877…, 1 − (4/5)·that = 0.08898…).
The theorem uses only `riemann_nonneg`, `pi_gt` and `mass_bound`.

The three conductor-43 input theorems and `chi43_combination` are not combined in Lean: no theorem says that the
true expression exceeds 57361/433000. The README does not claim that.

## 3. Mutants

Copies under `/mnt/data/xdev-cache/chi4/review2/scratch`, built by `ff_make_mutants.py` and `ff_make_mutants2.py`
(each replacement asserted to occur exactly once), compiled one at a time by `ff_run_mutants.sh` with the command
of section 1. Raw output: `ff_mutants_output.txt` (the `_part1…5` files are the same output in pieces; I could not
delete them).

| # | Mutant | Result |
|---|---|---|
| M00 | control: unmodified + `#print axioms` for `term_mono`, `riemann_nonneg`, `s`, `riemann` + 3 probes | accepted, rc 0 |
| M01 | `s_grid_89` stated at 88/20 | rejected (`norm_num` leaves `False`) |
| M02 | `pi_gt` with 22/7 | rejected |
| M03 | `chi4_window_constant` with L ≤ 9/10 | rejected (proof no longer fits) |
| M04 | `chi4_window_constant` without `0 ≤ A1` | rejected (proof no longer fits) |
| M05 | `chi43_log_two` with 693/1000 | rejected |
| M06 | `chi43_sqrt_three` with 1733/1000 | rejected |
| M07 | `s_mono` without `0 ≤ x` | rejected |
| M08 | support claim from \|y\| ≥ 4 | rejected (proof no longer fits) |
| M09 | `chi43_combination` = 57362/433000 | rejected |
| M10 | `riemann_term_zero` from j ≥ 88 | rejected (proof no longer fits) |
| M11 | `chi43_gt_eighth` with 2/15 | rejected |
| M12 | `chi43_half_pi` with 1571/1000 | rejected |
| M13 | `term_mono` without `0 < c` | rejected |
| M14 | `chi4_window_constant` with L ≤ 1 | rejected (proof no longer fits) |
| M15 | `chi4_window_constant` concluding 3/25 < … | rejected (`linarith` fails) |
| M16 | `s_grid_88` stated at 89/20 | rejected |
| M17 | `chi43_log_two` lower bound 694/1000 | rejected |
| M18 | control: unmodified + 4 probes (`ff_probe_M18.lean.txt`) | accepted, rc 0 |
| M19 | README mutant: mass bound 11/10 | rejected (`decide` fails) |
| M20 | README mutant: s(4) > 1 | rejected |
| M21 | README mutant: −18/20 in `s` | rejected (`mass_bound` **and** `s_grid_89` fail) |
| M22 | README mutant: final constant with 9/10 | rejected |
| M23 | README mutant: 99 points | **accepted**, rc 0 |
| M24 | empty Riemann sum (`Finset.range 0`) | **accepted**, rc 0 |

A rejection marked "proof no longer fits" only shows that the old proof script fails. For four of those I had the
kernel check the negation instead (all rc 0, three standard axioms): `FFProbe.hA0_needed` (M04),
`FFProbe.s_mono_needs_nonneg` (M07), `FFProbe2.L_9_10_false` (M03, hence M14), `FFProbe2.support_4_false` (M08).
M10 is false by `s_grid_88`; M13 is false at c = −1, t = 0, u = 1/2 (by hand, not kernel-checked).
`FFProbe2.riemann_eq_89` kernel-checks that `riemann` equals the sum over the first 89 terms.

## 4. Scripts

`/mnt/data/xdev-cache/venv-arb/bin/python3 -I <script>` (Python 3.14.7, python-flint 0.9.0); raw output in
`ff_scripts_output.txt`.

| Run | Exit | Output |
|---|---|---|
| `verify_chi4_arb.py` | 0 | the five lines of README lines 26–30, character for character |
| `verify_chi4_arb.py --wrong` | 1 | S(0) = −3.98589 (False), support True, A1 = 1.60603 (False), 1 − L·A1 = −0.28482 (False) |
| `verify_chi43_arb.py` | 0 | 12 × `ok`, 0.132473441108545, "exact combination equals 57361/433000: True", true value 0.143305606567018, margin 0.0183056, `ALL OK` |
| `verify_chi43_arb.py --wrong` | 1 | 12 × `ok`, lower bound −0.672026558891455, `> 1/8: False`, `NOT OK` |
| `computations/check_shift_bound.py` | 0 | `Exact lower bound: 57361/433000 > 1/8 for chi_43 at L=3/2.` |
| `computations/check_chi4_window.py` | 0 | exact certificate line |

- **Exact `fmpq` identity** (`verify_chi43_arb.py` lines 30–32): correct. Python `Fraction` gives 57361/433000 for
  the same expression, and so does the kernel (`chi43_combination`). See N7 for what it does not test.
- **Bracket assertion** (`verify_chi4_arb.py` line 37): correct. Arb comparisons return True only when certified
  (an undecidable comparison returns False for both `<` and `>`, so the assertion would fire). The endpoints are
  exact (radius 0 after 120 decided bisection steps) and S(y0) − 1 = −2.75e−37, S(y1) − 1 = +6.08e−37. It passes in
  both modes.
- The exit codes are as the README says.

## 5. README and Lean header against the facts

Sentences checked and found exact: README lines 26–30 (output), 34–36 (`--wrong`), 40–43 (0.90413, −0.1060,
0.1152), 57–59, the table at 63–71 as statements (subject to N4), 80–81, the mutant table 85–91 (M19–M23), 93–94
(equal sums, `riemann_eq_89`), 101–106, 115–116 (exit codes), 120–121. `second-verification/` is unchanged since
commit `18ed3ff`, as line 112 says. Discrepancies are the notes below.

## Notes

- **N1 (README line 61, wrong count).** "17 declarations in all, same three axioms each". The file has 19 theorems
  and 2 definitions. 17 is the number of `#print axioms` lines; `term_mono` and `riemann_nonneg` are not printed.
  They do have the same three axioms (M00). The Lean header itself states no count.
- **N2 (README lines 47–55, stale output).** "ends with `#print axioms`, whose output was" is followed by 4 lines;
  the present output has 17. "about 20 s": 29 s here, 30 s in the producer's own `lean_compile_output.txt`.
- **N3 (README line 61 and 73; Lean lines 52–56, overstated).** "to tie the pieces together" / "the pieces are now
  tied together". Only π is tied: `chi4_window_constant` uses `riemann_nonneg`, `pi_gt`, `mass_bound`. `s_neg`,
  `s_mono`, `one_lt_s_of_five_le_abs`, `s_grid_88/89`, `riemann_term_zero` are used by no final statement, and
  nothing links `riemann` to an integral or to the support. M24 shows it: with an empty sum the whole file still
  compiles. README lines 95–97 state this limit for `chi4_window_positive` only; apart from π it holds equally for
  `chi4_window_constant`.
- **N4 (README lines 65–66 and 73–75; Lean line 13 and docstring line 81).** (a) `s` is defined on ℚ, so `s_mono`
  and the support lemma are proved for rational y only; the integral argument needs them for real y. The same
  proofs would work over ℝ, but that is not what the file contains, and the README table does not say "rational".
  (b) The remaining hypothesis is described as "monotonicity of S". The argument needs S ≥ s and the monotonicity
  of **s** (the manuscript says "this explicit even lower symbol increases"); monotonicity of S is not used.
- **N5 (Lean header lines 6–13, self-contradiction).** Line 6 says "three of the exact rational inequalities" and
  line 7 says the elementary bound on pi is "NOT covered here"; line 13 lists "pi > 157/50" under what the file
  does not check. `pi_gt` now proves it, as lines 14–16 say. README line 12 ("the three exact rational
  inequalities") and lines 78–79 (π > 157/50 inside `hA`) are true of `chi4_window_positive` but no longer
  describe the file as a whole.
- **N6 (README lines 75–76, count).** "the other nine numeric inputs (log 3, log 5, log 43, log π, γ, the two
  exponentials)". Of the 12 script claims, Lean covers 4 (`1/2 < log 2 < 3/4`, `log 2 < 347/500`, √3, π/2), so 8
  remain: two on log 3, log 5, log 43, log π, γ, two exponentials. Counting the manuscript's nine displayed bounds
  plus three window conditions gives 8 as well.
- **N7 (`verify_chi43_arb.py` lines 30–33).** `low_q` is a second, hand-typed copy of the expression, not built
  from `base`, `gam`, `prime`. So the exact test does not test the `low` that is printed and compared with 1/8,
  and under `--wrong` the script prints "exact combination equals 57361/433000: True" next to a lower bound of
  −0.672. The exit code is still right (1), through `low > 1/8`.
- **N8 (README line 89).** "−17/20 → −18/20: rejected (mass bound fails)": on the present file `s_grid_89` fails
  too (M21). Not an error, just incomplete.
- **N9.** `chi4_window_constant` accepts negative L. Harmless, and the README states the hypotheses exactly; with
  `0 ≤ L` the hypothesis `0 ≤ A1` could be dropped.

## Not checked

- The analytic content: S ≥ s (digamma series), the Riemann-sum inequality over ℝ, the Fourier/Cauchy–Schwarz
  step, and all of Chapter 39's analysis (shift radii, gamma integral).
- No `leanchecker`/`lean4checker` replay and no `lake build`; the file was compiled with `lean` against prebuilt
  oleans whose match to the Mathlib checkout I did not verify beyond the checkout's revision.
- The second verifier's figure of 0.933 for varying β (README line 42) and everything else in its report.
- The pre-existing parts of `verify_chi4_arb.py` (integral enclosure, slack term) beyond reading them.
- Same machine, same toolchain and same model family as the producer.

## Files in this directory written by this verifier

`REPORT_extension_first_filter.md`, `ff_compile_output.txt`, `ff_make_mutants.py`, `ff_make_mutants2.py`,
`ff_run_mutants.sh`, `ff_probe_M18.lean.txt`, `ff_mutants_output.txt` (and `_part1…5`), `ff_scripts_output.txt`.
`lean_compile_output.txt` was already there and is untouched. No existing file was modified; nothing was
committed, pushed or posted.
