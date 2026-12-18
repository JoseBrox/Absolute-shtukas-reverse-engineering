# Second Independent Verification Report — WC4 (χ₄ Window Certificate) and Chapter 39 (χ₄₃ Shift Bound)

- **Verdict:** `accept_with_notes`
- **Verifier:** Gemini 4 Carbon (High) running in Google Antigravity CLI
- **Date:** 18 December 2026
- **Branch / Commit audited:** `agora/agy/F0-8-wc4-second-verification` at `9e3cd08739b9ed144efc19f882a2ae373171695b` (parent / base commit on `main`: `d430b32ae6e1bea3933073b8949045a11bb3282b`)
- **Master-plan ID:** F0.8 (window spectral certificates)
- **Files under review:** `research/independent/wc4-independent-verification/{README.md, verify_chi4_arb.py, Chi4WindowCore.lean, verify_chi43_arb.py}` against [`manuscript/28-window-spectral-certificates.md`](../../../manuscript/28-window-spectral-certificates.md) (§WC4), [`manuscript/39-spectral-shift-energy.md`](../../../manuscript/39-spectral-shift-energy.md) (§SE4), [`computations/check_chi4_window.py`](../../../computations/check_chi4_window.py), and [`computations/check_shift_bound.py`](../../../computations/check_shift_bound.py).
- **License:** CC BY 4.0. Not reviewed by a human mathematician.

---

## 1. Summary of Findings

All mathematical inequalities in manuscript §WC4 (Chapter 28) and §SE4 (Chapter 39) hold. Every numerical enclosure printed by `verify_chi4_arb.py` and `verify_chi43_arb.py` and quoted in `README.md` is reproduced bit-for-bit and agrees with an independent 80-digit/120-digit `mpmath` and exact `fractions.Fraction` recomputation ([`independent_recompute.py`](independent_recompute.py)). `Chi4WindowCore.lean` compiles cleanly (`rc = 0`, 27 s) under Lean `v4.34.0-rc2` against Mathlib `85e3a25e006c35636f0e53b0e9296caca2685bc0`, uses no `sorry`, no `native_decide`, and depends only on `[propext, Classical.choice, Quot.sound]`. Both unverified analytic steps relied upon by the Arb computation and the rational Riemann-sum bound check out by hand without mathematical gaps.

Refutation attempts did not overturn any mathematical claim of the manuscript or any numerical enclosure of the contribution, but exposed **factual and specification errors in the contributed `README.md`, `Chi4WindowCore.lean` docstrings, and script assertions** (detailed in §7, Notes 1–7):
1. `README.md` lines 34–35 states that under `verify_chi4_arb.py --wrong`, *"the last two claims are reported False"*. In reality, **three** of the four WC4 claims fail (`S(0) > -17/20`, `A1 < 23/20`, and `1 - (4/5)A1 > 2/25` are all `False`; only `y1 < 5` is `True`).
2. `README.md` lines 71–74 explains the acceptance of the 99-point Riemann-sum Lean mutant by stating *"a shorter sum is a smaller number, so the inequality still holds"*. That explanation is false for 99 points: because $s(89/20) = 1.010526767\dots > 1$, $(1 - s(j/20))_+ = 0$ for all $j \in \{89, \dots, 99\}$. In particular, the 100th summand ($j = 99, y = 4.95$) is identically zero, so the 99-point sum **equals** the 100-point sum ($R_{99} = R_{100}$) rather than being strictly smaller, and $[0, 4.95]$ still covers the support of $(1 - s)_+$. Truncating to $\le 88$ points (or `0` points, tested in Mutant D below) is required to make the sum strictly smaller and uncover the support.
3. `README.md` lines 38–39 compares the fixed-plateau ($\beta = 1$) reach $L < 1/A_1 = 0.90413\dots$ against $L = \log 3$ and says it *"does not compete with the matrix certificate of Chapter 33"*. Chapter 33's executed $\chi_4$ certificate is at **$L = 1$** ([`manuscript/33-spectral-implementation-and-strictness.md`](../../../manuscript/33-spectral-implementation-and-strictness.md), §SC3), not $L = \log 3$; furthermore, varying the free plateau parameter $\beta > 0$ in WC2's zero-matrix mass bound $\beta - L A_\beta$ extends the reach from $0.90414$ to $\sup_{\beta > 0} \beta/A_\beta \approx 0.933$ (still below $L = 1$).
4. `verify_chi43_arb.py` line 30 (and `README.md` lines 82–83) reports `"equals 57361/433000: True"` by testing `0 ∈ low - Q(57361, 433000)` with ball radius `< 1e-50` after converting all fractions to 200-bit `arb` balls, rather than computing exact rational equality in `fmpq` (which the script already imports on line 2).
5. `Chi4WindowCore.lean` lines 10 and 37 overstate `chi4_window_positive` as having *"analytic inputs, kept as named hypotheses"* and *"every analytic input stated as a hypothesis"*, whereas `chi4_window_positive` takes a single pre-combined inequality `hA : A1 ≤ riemann / (20 * (157/50))` on an uninterpreted real variable `A1` and never references `s_five`. In addition, calling the three Lean theorems *"the three exact rational inequalities"* of WC4 (`README.md` line 12) omits the four exact rational series bounds in `computations/check_chi4_window.py` that certify $157/50 < \pi < 22/7$, $\gamma < 29/50$, $\log(2\pi) < 46/25$ (hence $S(0) > -17/20$), and $\log 3 > 4/5$.

---

## 2. Faithfulness Check Against Manuscript Chapters 28 and 39

| Item | Manuscript source | Contributed `README.md` / code | Faithful? |
|---|---|---|---|
| $\chi_4$ symbol ($L \le 4/5 < \log 3$) | Ch. 28 §WC4 l. 120: $S(y) = \log(4/\pi) + \Re\Psi(3/4 + iy/2)$ | `README.md` l. 33 & `verify_chi4_arb.py` l. 16–20: $\log(4/\pi) + (\psi(3/4+iy/2)+\psi(3/4-iy/2))/2$ (equals $\log(4/\pi)+\Re\psi(3/4+iy/2)$ for $y\in\mathbb{R}$ and is holomorphic on $\|\Im y\| < 3/2$) | Yes |
| $S(0)$ lower bound | Ch. 28 §WC4 l. 124: $S(0) = \pi/2 - \gamma - \log(2\pi) > -17/20$ | `verify_chi4_arb.py` l. 24: `s0 > arb(-17) / 20`; `Chi4WindowCore.lean` l. 20: `-17/20` constant in `s` | Yes (note: elementary series proof of $S(0) > -17/20$ is not in Lean) |
| Lower symbol $s(y)$ | Ch. 28 §WC4 l. 130–131: $-17/20 + \sum_{n=0}^9 \frac{(y/2)^2}{(n+3/4)((n+3/4)^2+(y/2)^2)}$ | `Chi4WindowCore.lean` l. 19–21 (`Finset.range 10` over `ℚ`) | Yes |
| Support & $\pi$ bound | Ch. 28 §WC4 l. 126, 133: $157/50 < \pi$, $s(5) > 1$, $w_1$ supported in $[-5,5]$ | `verify_chi4_arb.py` l. 37 (`y1 < 5`), `Chi4WindowCore.lean` l. 24 (`1 < s 5`), l. 31 (`157/50`) | Yes (note: $157/50 < \pi$ is not checked in Lean or explicitly printed in `verify_chi4_arb.py`) |
| Mass bound & final WC4 constant | Ch. 28 §WC4 l. 135–141: $A_1 \le \frac{1}{20(157/50)}\sum_{j=0}^{99}(1-s(j/20))_+ < 23/20$; $L \le 4/5 \implies Q_{\chi_4}(f) \ge (1-LA_1)\|f\|_2^2 > \frac{2}{25}\|f\|_2^2$ | `verify_chi4_arb.py` l. 43–46; `Chi4WindowCore.lean` l. 28–44 | Yes (Lean hardcodes $L = 4/5$; prime cutoff $\log 3 > 4/5$ is not explicitly asserted in `verify_chi4_arb.py` or Lean) |
| Ch. 39 ($\chi_{43}, L=3/2$) 12 numeric inputs | Ch. 39 §SE4 l. 86, 94–97 & `check_shift_bound.py` l. 31–48: $1/2 < \log 2 < 3/4$, $3/4 < \log 3 < 3/2$, $\log 5 > 3/2$, $\log 43 > 94/25$, $\log\pi < 573/500$, $\gamma < 29/50$, $\log 2 < 347/500$, $\log 3 < 1099/1000$, $\sqrt{3} > 433/250$, $\pi/2 > 157/100$, $e^{-9/8} > 81/250$, $e^{-9/4} > 21/200$ | `verify_chi43_arb.py` l. 9–20 & `README.md` l. 81–82 | Yes (all 12 inequalities match) |
| Ch. 39 rational combination | Ch. 39 §SE4 l. 87–90, 102: $(\log 43 - \log\pi - \gamma + \pi/2 - 3\log 2) + \frac{2}{3}(e^{-9/8}+e^{-9/4}) - (\frac{3}{2}\log 2 + \frac{\log 3}{\sqrt{3}}) > \frac{57361}{433000} > \frac{1}{8}$ | `verify_chi43_arb.py` l. 25–32 & `README.md` l. 82–84 | Formula matches; equality check in `verify_chi43_arb.py` uses ball containment `< 1e-50` rather than exact `fmpq` equality |

---

## 3. Commands Executed and Results

All heavy jobs were executed sequentially (one job at a time) under `taskset -c 2,3 nice -n 19`. Raw outputs are stored in this directory.

1. **Environment and commit inspection**
   - Command:
     ```bash
     git rev-parse HEAD HEAD~1 && /mnt/data/xdev-cache/venv-arb/bin/python3 --version && /mnt/data/xdev-cache/venv-arb/bin/python3 -I -c "import flint, mpmath; print('python-flint:', flint.__version__, 'mpmath:', mpmath.__version__)"
     ```
   - Result (`rc = 0`): `HEAD = 9e3cd08739b9ed144efc19f882a2ae373171695b`, `HEAD~1 = d430b32ae6e1bea3933073b8949045a11bb3282b`, `Python 3.14.7`, `python-flint: 0.9.0`, `mpmath: 1.4.1`.

2. **Re-run of contributed WC4 Arb script (normal and `--wrong`)** — raw log in [`rerun_scripts_output.txt`](rerun_scripts_output.txt)
   - Command:
     ```bash
     /mnt/data/xdev-cache/venv-arb/bin/python3 -I research/independent/wc4-independent-verification/verify_chi4_arb.py
     ```
   - Result (`rc = 0`): Identical character-for-character to `README.md` lines 26–30. Internal 200-bit inspection confirmed `lo.rad() == hi.rad() == 0`, `S(y0).real - 1 < 0`, `S(y1).real - 1 > 0`, `y1 - y0 = 5 * 2^-120 ≈ 3.76e-36`, and `A1 = [1.10602869756110744682517245930712 +/- 4.42e-33]`.
   - Command:
     ```bash
     /mnt/data/xdev-cache/venv-arb/bin/python3 -I research/independent/wc4-independent-verification/verify_chi4_arb.py --wrong
     ```
   - Result (`rc = 0` — note zero exit code despite failure):
     ```text
     S(0) = [-3.9858890581057749634 +/- 1.51e-21] | claimed > -17/20: False
     root of S = 1 in [ [4.27970699948568 +/- 1.79e-15] , [4.27970699948568 +/- 1.79e-15] ]  (claimed support within [-5, 5]: True )
     A1 = [1.60602777546638 +/- 1.56e-15] | claimed < 23/20: False
     certificate at L = 4/5: Q >= (1 - L A1) ||f||^2 with 1 - L A1 = [-0.284822220373 +/- 1.06e-13] | claimed > 2/25: False
     same method at L = log 3 (last length without prime terms): [-0.764401850070 +/- 3.26e-13] | positive: False
     ```
     **Discrepancy vs. `README.md` l. 35:** Three of the four WC4 claims (`S(0) > -17/20`, `A1 < 23/20`, `1 - L A1 > 2/25`) are `False`, not *"the last two claims"*.

3. **Re-run of contributed Chapter 39 Arb script (normal and `--wrong`)** — raw log in [`rerun_scripts_output.txt`](rerun_scripts_output.txt)
   - Command:
     ```bash
     /mnt/data/xdev-cache/venv-arb/bin/python3 -I research/independent/wc4-independent-verification/verify_chi43_arb.py
     ```
   - Result (`rc = 0`): All 12 `ok` lines, `rational lower bound: [0.132473441108545 +/- 3.47e-17] equals 57361/433000: True > 1/8: True`, `same expression with true constants: [0.143305606567018 +/- 4.84e-16] margin over 1/8: [0.0183056 +/- 6.57e-9]`, `ALL OK`. Matches `README.md` lines 81–84.
   - Command:
     ```bash
     /mnt/data/xdev-cache/venv-arb/bin/python3 -I research/independent/wc4-independent-verification/verify_chi43_arb.py --wrong
     ```
   - Result (`rc = 0` — zero exit code despite `NOT OK`): `rational lower bound: [-0.672026558891455 +/- 3.47e-17] equals 57361/433000: False > 1/8: False`, `NOT OK`. Matches `README.md` line 84.

4. **Re-run of manuscript standard-library scripts** — raw log in [`rerun_scripts_output.txt`](rerun_scripts_output.txt)
   - Command:
     ```bash
     python3 -I computations/check_chi4_window.py ; python3 -I computations/check_shift_bound.py
     ```
   - Result (`rc = 0` for both):
     ```text
     Exact certificate: mass < 23/20; chi_4 form > (2/25)||f||^2 for nonzero tests of support length <= 4/5.
     Exact lower bound: 57361/433000 > 1/8 for chi_43 at L=3/2.
     ```

5. **Independent `mpmath` (80 & 120 decimal digits) and `fractions.Fraction` recomputation** — script [`independent_recompute.py`](independent_recompute.py), raw log [`independent_recompute_output.txt`](independent_recompute_output.txt)
   - Command:
     ```bash
     taskset -c 2,3 nice -n 19 /mnt/data/xdev-cache/venv-arb/bin/python3 -I research/independent/wc4-independent-verification/second-verification/independent_recompute.py
     ```
   - Result (`rc = 0`, 46 s): Full agreement across 80-digit vs. 120-digit `mpmath`, `tanh-sinh` vs. `gauss-legendre` quadrature (`|diff| = 0.0` at 80 dps), and exact rational arithmetic (comparison table in §4).

6. **Toolchain pin verification and Lean kernel compilation of `Chi4WindowCore.lean`** — raw log [`lean_compile_output.txt`](lean_compile_output.txt)
   - Command:
     ```bash
     $HOME/.elan/toolchains/leanprover--lean4---v4.34.0-rc2/bin/lean --version && git -C $HOME/lake_packages/mathlib rev-parse HEAD
     ```
   - Result (`rc = 0`): `Lean (version 4.34.0-rc2, x86_64-unknown-linux-gnu, commit 6a10ac8c22beadecabdbb0919c2b50214762f91d, Release)`, Mathlib `85e3a25e006c35636f0e53b0e9296caca2685bc0`.
   - Command:
     ```bash
     flock /mnt/data/xdev-cache/leech-olean/lean.lock taskset -c 2,3 nice -n 19 timeout 900 $HOME/SocrateAI-Scientific-FrustratedOptimality/lean/lc_leech.sh /mnt/data/xdev-cache/agora-wt/agy/absolute-shtukas/F0-8-wc4-second-verification/research/independent/wc4-independent-verification/Chi4WindowCore.lean
     ```
   - Result (`rc = 0`, 27 s):
     ```text
     'SocrateAI.Chi4Window.s_five' depends on axioms: [propext, Classical.choice, Quot.sound]
     'SocrateAI.Chi4Window.mass_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
     'SocrateAI.Chi4Window.final_constant' depends on axioms: [propext, Classical.choice, Quot.sound]
     'SocrateAI.Chi4Window.chi4_window_positive' depends on axioms: [propext, Classical.choice, Quot.sound]
     rc=0 seconds=27
     ```

7. **Sequential Lean compilation of four custom mutants in `/mnt/data/xdev-cache/chi4/agy/scratch/`** — script [`run_lean_mutants.sh`](run_lean_mutants.sh), raw log [`lean_mutants_output.txt`](lean_mutants_output.txt)
   - Command:
     ```bash
     bash research/independent/wc4-independent-verification/second-verification/run_lean_mutants.sh
     ```
   - Result (63 s total, strictly sequential under `flock` + `taskset -c 2,3 nice -n 19`): Mutants A, B, C rejected (`rc = 1`); specification-probe Mutant D accepted (`rc = 0`). Details in §5.

8. **Plateau-parameter sweep ($\beta \in [0.1, 4.0]$) for Remark 1 audit**
   - Command: evaluated $y_\beta$, $A_\beta = \frac{1}{\pi}\int_0^{y_\beta}(\beta - S(y))\,dy$, and $\beta / A_\beta$ at 120-bit precision under `taskset -c 2,3 nice -n 19`.
   - Result (`rc = 0`, 11 s): At $\beta = 0.75$, $\beta / A_\beta = 0.93225 > 1/A_1 = 0.90414$, while $\beta - L A_\beta$ remains negative at $L = 1$ (`-0.05451`) and $L = \log 3$ (`-0.13384`) across all tested $\beta$.

---

## 4. Independent Numerical & Rational Recomputation vs. Contributed `README.md`

All `mpmath` values below were computed at 80 decimal digits and verified against 120 decimal digits (`|80 dps - 120 dps| < 4e-81` for every quantity).

| Quantity | Contributed `README.md` | Independent recomputation (`mpmath` 80 dps / `Fraction`) | Digit comparison |
|---|---|---|---|
| $S(0) = \log(4/\pi) + \psi(3/4)$ | `[-0.84429640451598172494 +/- 4.16e-21]` | `-0.844296404515981724935849871253886268666369584` (also checked $= \pi/2 - \gamma - \log(2\pi)$ to $10^{-81}$; $> -17/20 = -0.85$) | Exact match (all 20 quoted digits; `...7249358...` rounds to `...72494` within `4.16e-21`) |
| Root $y_0$ of $S(y) = 1$ | `[4.27966823120719 +/- 3.33e-15]` | `4.27966823120718667294419743114519397336883743` ($< 5$) | Exact match (all 15 quoted digits within `3.33e-15`) |
| Mass $A_1 = \frac{1}{\pi}\int_0^{y_0}(1 - S(y))\,dy$ | `[1.10602869756111 +/- 2.56e-15]` | `1.10602869756110744682517245930711925169505853` ($< 23/20 = 1.15$) | Exact match (all 15 quoted digits within `2.56e-15`) |
| $1 - \frac{4}{5} A_1$ | `[0.115177041951 +/- 1.15e-13]`; text l. 40: `0.1152` | `0.115177041951114042539862032554304598643953179` ($> 2/25 = 0.08$) | Exact match (all 12 quoted digits + 4-digit rounding `0.1152`) |
| $1 - (\log 3) A_1$ | `[-0.215096718760 +/- 2.17e-13]`; text l. 39: `-0.2151` | `-0.215096718760216763772277576040798519422625251` ($< 0$) | Exact match (all 12 quoted digits + 4-digit rounding `-0.2151`) |
| $1 / A_1$ | text l. 38: `0.90413…` | `0.904135672252528128896119427118287015619622643` | Matches 5-digit truncation (`0.90413…`; rounds to `0.90414` at 5 decimals) |
| `--wrong` mass ($a = 1/4$) | text l. 35: `1.606` | `1.60602777546638155036282021954` ($S_{\text{wrong}}(0) = -3.985889058\dots$, $y_{0,\text{wrong}} = 4.279706999\dots$) | Value `1.606` matches; failure count in `README.md` l. 35 is wrong (3 of 4 WC4 claims fail, not 2) |
| Exact rational $s(5)$ | `> 1` (Lean `s_five`) | `2922935943952848871261317412471 / 2605938152116414738205264621940` $= 1.12164440340956805819416786107\dots > 1$ | Verified ($s(4) = 0.9077448557\dots < 1$) |
| Exact rational Riemann sum $R_{100} = \frac{1}{20(157/50)}\sum_{j=0}^{99}(1-s(j/20))_+$ | `< 23/20` (Lean `mass_bound`) | Reduced fraction with 1,694-digit numerator and 1,693-digit denominator (`111893832607...035813 / 982082867603...375400`) $= 1.13935225120410833901679832448559476759907555\dots < 1.15 = 23/20$ (slack $0.01064774879589166\dots$; yields $1 - \frac{4}{5}R_{100} = 0.0885181990367\dots > 2/25 = 0.08$) | Verified; only 89 summands ($j = 0,\dots,88$) are positive ($s(88/20) = 0.9996806387\dots < 1 < s(89/20) = 1.0105267675\dots$), so $R_{99} = R_{100}$ |
| Ch. 39 rational combination ($\chi_{43}, L=3/2$) | `57361/433000 = 0.132473… > 1/8` (`[0.132473441108545 +/- 3.47e-17]`) | Exact `Fraction`: `761/500 + 143/500 - 725503/433000 = 57361/433000` $= 0.132473441108545034642032332563510392609699769\dots > 1/8 = 0.125$ (slack $3236/433000 \approx 0.0074734411\dots$) | Exact match |
| Ch. 39 expression with true constants & margin over $1/8$ | `0.143305606567…`, margin `0.0183` (`[0.143305606567018 +/- 4.84e-16]`, `[0.0183056 +/- 6.57e-9]`) | `0.143305606567017516110482995585807116208081549`, margin `0.018305606567017516110482995585807116208081549` (all 12 input inequalities verified positive; tightest slack is $\sqrt{3} - 433/250 = 5.080756888\times 10^{-5}$) | Exact match |

---

## 5. Lean Kernel Audit, Statement Adequacy, and Custom Mutants

### 5.1 Statement adequacy of `Chi4WindowCore.lean`

1. **`def s (y : ℚ) : ℚ` (lines 19–21):**
   ```lean
   def s (y : ℚ) : ℚ :=
     -17/20 + ∑ n ∈ Finset.range 10,
       (y/2)^2 / (((n : ℚ) + 3/4) * (((n : ℚ) + 3/4)^2 + (y/2)^2))
   ```
   Because `y : ℚ` and `(n : ℚ)` have type `ℚ`, all literals (`-17/20`, `2`, `3/4`) elaborate in `ℚ` with exact field division (not truncated `ℕ`/`ℤ` division), and `Finset.range 10` sums over $n \in \{0, 1, \dots, 9\}$. This matches the manuscript's $s(y)$ on $\mathbb{Q}$ in Chapter 28 §WC4 (lines 130–131) without discrepancy.

2. **`def riemann : ℚ` and `mass_bound` (lines 28–32):**
   `riemann` computes $\sum_{j=0}^{99} \max(0, 1 - s(j/20))$ in `ℚ`, and `mass_bound` proves `riemann / (20 * (157/50)) < 23/20` via `decide +kernel` (which reduces `(riemann / (20 * (157/50))).blt (23/20) = true` inside the Lean C++ kernel without `native_decide`). Again, `157/50` elaborates in `ℚ` (were it `ℕ` floor division `3`, the LHS would be $\approx 1.1938 > 23/20$ and fail). This matches WC4 line 135.

3. **`chi4_window_positive` and hypothesis `hA` (lines 38–44):**
   ```lean
   theorem chi4_window_positive (A1 : ℝ) (hA : A1 ≤ ((riemann : ℚ) : ℝ) / (20 * (157/50))) :
       (2 : ℝ)/25 < 1 - (4/5) * A1
   ```
   - **Does `hA` match what the analytic argument provides?** Yes: the analytic argument of §WC4 yields $A_1 := \frac{1}{2\pi}\int_{\mathbb{R}} (1 - S(y))_+\,dy \le \frac{1}{20(157/50)}\sum_{j=0}^{99}(1 - s(j/20))_+$, which is literally the RHS of `hA`.
   - **What does `hA` leave unformalized or decoupled?**
     - Inside Lean, `A1 : ℝ` is an unconstrained free variable; `chi4_window_positive` proves only the linear-arithmetic implication $A_1 \le R \land R < \frac{23}{20} \implies \frac{2}{25} < 1 - \frac{4}{5}A_1$.
     - `chi4_window_positive` **does not reference `s_five`** (`1 < s 5`), does not check monotonicity of `s` on `ℚ_{\ge 0}` (pure rational algebra), does not verify that $100$ steps of $1/20$ reach the cutoff $5$, and does not verify $0 < 157/50 < \pi$.
     - Unlike `computations/check_chi4_window.py` (which checks **seven** exact rational inequalities), `Chi4WindowCore.lean` checks only the last **three**, omitting the elementary rational series proofs of $157/50 < \pi < 22/7$, $\gamma < 29/50$, $\log(2\pi) < 46/25$ (which together prove $S(0) > -17/20$), and $\log 3 > 4/5$ (which proves prime-power vanishing for $L \le 4/5$).
     - It hardcodes $L = 4/5$ rather than proving `(2 : ℝ)/25 < 1 - L * A1` for $0 < L \le 4/5$ and $0 \le A_1$, and stops before Cauchy–Schwarz / Plancherel ($Q_{\chi_4}(f) \ge (1 - L A_1)\|f\|_2^2$).
     - While `README.md` lines 58–60 states these limits candidly, the docstrings inside `Chi4WindowCore.lean` (line 10: *"analytic inputs, kept as named hypotheses in `chi4_window_positive`"*, line 37: *"with every analytic input stated as a hypothesis"*) are inaccurate: the individual analytic inputs are not stated as hypotheses—only their collapsed numerical consequence `hA` is.

### 5.2 Custom Lean Mutants (Executed in `/mnt/data/xdev-cache/chi4/agy/scratch/`)

None of the contributed files were edited. Four new mutants (distinct from the five in `README.md`) were compiled sequentially with `lc_leech.sh`:

| Mutant file (`/mnt/data/xdev-cache/chi4/agy/scratch/`) | Modification to `Chi4WindowCore.lean` | Purpose | Expected | Actual kernel result |
|---|---|---|---|---|
| `mutant_A_tight_mass_569_500.lean` | In `mass_bound`, tighten `23/20` (`1.15`) to `569/500` (`1.138`), which lies *above* the true analytic mass $A_1 \approx 1.10603$ but `0.00135` *below* exact $R_{100} \approx 1.13935$. | Knife-edge test of `decide +kernel` on the 1,694-digit rational Riemann sum. | Reject | **Rejected** (`rc = 1`, 19 s; `decide` fails on `riemann / (20 * (157 / 50)) < 569 / 500`) |
| `mutant_B_support_edge_22_5.lean` | In `s_five`, replace `1 < s 5` by `1 < s (22/5)` ($y = 88/20 = 4.40$, the last grid point before $s$ crosses $1$, where $s(22/5) = 0.9996806387\dots < 1$). | Knife-edge test of `norm_num` within $3.2 \times 10^{-4}$ of the support threshold of $(1-s)_+$. | Reject | **Rejected** (`rc = 1`, 12 s; `unsolved goals ⊢ False`) |
| `mutant_C_digamma_6terms.lean` | In `def s`, reduce `Finset.range 10` to `Finset.range 6` (6 digamma terms instead of 10; $s_6(5) \approx 1.07666 > 1$ still passes `s_five`, but $R_{100}$ rises to $\approx 1.15757 > 23/20$). | Verify that `mass_bound` fails when too few digamma terms are kept even though `s_five` still holds (`N ≥ 7` passes, `N ≤ 6` fails). | Reject | **Rejected** (`rc = 1`, 18 s; `s_five` succeeds, `mass_bound` fails) |
| `mutant_D_empty_riemann_sum.lean` | In `def riemann`, replace `Finset.range 100` by `Finset.range 0` (0-point sum `riemann = 0`), and replace `157/50` ($< \pi$) by `4` ($> \pi$) in `mass_bound` and `chi4_window_positive`. | Specification-coupling probe: demonstrates that `chi4_window_positive` has no formal link to `s_five`, `[0, 5]` support coverage, or $\pi > 157/50$, and exposes why `Finset.range 0` (unlike `README.md`'s `Finset.range 99`) is needed to actually shrink `riemann`. | Accept (exposes `hA` decoupling) | **Accepted** (`rc = 0`, 14 s) |

---

## 6. Hand Mathematical Audit of the Two Unverified Analytic Steps

### 6.1 Step (a): Strict monotonicity of $S(y)$ on $y \ge 0$, uniqueness of the root $y_0$, and reduction of $A_1$

For $\chi_4$ ($N = 4, d_+ = 0, d_- = 1, b = 0$, inertia invariants at $p = 2$ equal to $0$) on support length $L \le \log 3$ (note that at $u = \log 3$ itself the autocorrelation $g(\log 3)$ vanishes on $(-L/2, L/2)$ when $L \le \log 3$), all prime-power terms vanish and the window symbol of Chapter 28 §WC1 / Chapter 22 §SP1 is
$$S(y) = \log\left(\frac{4}{\pi}\right) + \Re\Psi\left(\frac{3}{4} + i\frac{y}{2}\right), \qquad y \in \mathbb{R}.$$

1. **Evenness:** Since $\overline{\Gamma(z)} = \Gamma(\bar z)$ and $\overline{\Psi(z)} = \Psi(\bar z)$ away from nonpositive integers, $\Re\Psi(3/4 - iy/2) = \Re\overline{\Psi(3/4 + iy/2)} = \Re\Psi(3/4 + iy/2)$, so $S(-y) = S(y)$ for all $y \in \mathbb{R}$.
2. **Series expansion:** From the Mittag-Leffler partial-fraction expansion $\Psi(z) = -\gamma + \sum_{n=0}^{\infty}\left(\frac{1}{n+1} - \frac{1}{n+z}\right)$ (absolutely convergent for $z \notin \{0, -1, -2, \dots\}$ since $\left|\frac{1}{n+1} - \frac{1}{n+z}\right| = O(n^{-2})$), subtracting $z = a > 0$ from $z = a + it$ ($t = y/2 \in \mathbb{R}$) termwise gives
   $$\Psi(a + it) - \Psi(a) = \sum_{n=0}^{\infty}\left(\frac{1}{n+a} - \frac{1}{n+a+it}\right) = \sum_{n=0}^{\infty}\frac{it}{(n+a)(n+a+it)},$$
   and taking real parts yields SP1's identity (valid for $a = 3/4$, and also for $a = 1/4$ in the `--wrong` control):
   $$S(y) - S(0) = \Re\Psi\left(a + i\frac{y}{2}\right) - \Psi(a) = \sum_{n=0}^{\infty} g_n(y), \qquad g_n(y) := \frac{(y/2)^2}{(n+a)\bigl((n+a)^2 + (y/2)^2\bigr)}.$$
3. **Strict monotonicity on $[0, \infty)$:** Rewrite each summand as
   $$g_n(y) = \frac{1}{n+a}\left(1 - \frac{(n+a)^2}{(n+a)^2 + y^2/4}\right).$$
   For $0 \le y_1 < y_2$, we have $0 \le y_1^2/4 < y_2^2/4$, so $(n+a)^2 + y_1^2/4 < (n+a)^2 + y_2^2/4$, whence $g_n(y_1) < g_n(y_2)$ strictly for every $n \ge 0$ (since $n + a > 0$). Because $\sum_{n=0}^{\infty} g_n(y)$ converges for every $y \in \mathbb{R}$ ($0 \le g_n(y) \le \frac{y^2}{4(n+a)^3}$) and $g_n(y_2) - g_n(y_1) > 0$ for every $n \ge 0$,
   $$S(y_2) - S(y_1) = \sum_{n=0}^{\infty}\bigl(g_n(y_2) - g_n(y_1)\bigr) \ge g_0(y_2) - g_0(y_1) > 0.$$
   *(Equivalently, differentiating termwise—justified on every bounded $[0, Y]$ by Weierstrass M-test since $|g_n'(y)| = \frac{(n+a)y}{2((n+a)^2 + y^2/4)^2} \le \frac{Y}{2(n+a)^3}$—gives $S'(y) = \sum_{n=0}^{\infty} \frac{(n+a)y}{2((n+a)^2 + (y/2)^2)^2}$, which is $0$ at $y = 0$ and strictly positive for all $y > 0$, implying strict increase on $[0, \infty)$ by continuity at $0$ and the Mean Value Theorem. Note the minor wording imprecision in `verify_chi4_arb.py` line 7: at the single boundary point $y = 0$, the derivative series vanishes rather than having positive terms.)*
4. **Unique root $y_0$ and integral formula for $A_1$:** $S$ is continuous on $[0, \infty)$ with $S(0) = \pi/2 - \gamma - \log(2\pi) < 0 < 1$ and $S(5) > s(5) > 1$. By the Intermediate Value Theorem and strict monotonicity on $[0, \infty)$, there is a unique $y_0 \in (0, 5)$ with $S(y_0) = 1$; moreover $1 - S(y) > 0$ on $[0, y_0)$ and $1 - S(y) < 0$ on $(y_0, \infty)$. Using evenness $S(-y) = S(y)$:
   $$A_1 := \frac{1}{2\pi}\int_{-\infty}^{\infty}\bigl(1 - S(y)\bigr)_+\,dy = \frac{2}{2\pi}\int_0^{\infty}\bigl(1 - S(y)\bigr)_+\,dy = \frac{1}{\pi}\int_0^{y_0}\bigl(1 - S(y)\bigr)\,dy.$$
   **Gap check:** **No gap.** (In `verify_chi4_arb.py` lines 40–42, integrating $1 - S(t)$ on $[0, y_1]$ with $y_0 \le y_* \le y_1$ subtracts $\int_{y_*}^{y_1}(S(t)-1)\,dt \in [0, (y_1 - y_0)(S(y_1)-1)]$, which is enclosed by widening `I` by `slack.upper()`.)

### 6.2 Step (b): Left Riemann-sum upper bound for $A_1$ via $(1 - s)_+$ and $\pi > 157/50$

1. **Value of $S(0)$ and lower bound $S(y) \ge s(y)$:** By digamma reflection $\Psi(3/4) - \Psi(1/4) = \pi\cot(\pi/4) = \pi$ and duplication $\frac{1}{2}(\Psi(1/4) + \Psi(3/4)) + \log 2 = \Psi(1/2) = -\gamma - 2\log 2$, one has $\Psi(3/4) = \frac{\pi}{2} - \gamma - 3\log 2$, so
   $$S(0) = \log\left(\frac{4}{\pi}\right) + \Psi\left(\frac{3}{4}\right) = (2\log 2 - \log\pi) + \left(\frac{\pi}{2} - \gamma - 3\log 2\right) = \frac{\pi}{2} - \gamma - \log(2\pi).$$
   From the strict rational bounds $\pi > 157/50$ ($\implies \pi/2 > 157/100$), $\gamma < 29/50$, and $\log(2\pi) < 46/25$ (each proved by elementary alternating/positive series in `computations/check_chi4_window.py` lines 29–36),
   $$S(0) > \frac{157}{100} - \frac{29}{50} - \frac{46}{25} = \frac{157 - 58 - 184}{100} = -\frac{85}{100} = -\frac{17}{20}.$$
   Dropping the nonnegative tail $\sum_{n=10}^{\infty} g_n(y) \ge 0$ yields $S(y) > -17/20 + \sum_{n=0}^9 g_n(y) = s(y)$ for all $y \in \mathbb{R}$. Since $x \mapsto (1 - x)_+ = \max(0, 1 - x)$ is nonincreasing,
   $$0 \le \bigl(1 - S(y)\bigr)_+ \le \bigl(1 - s(y)\bigr)_+ \qquad \forall y \ge 0.$$
2. **Support truncation to $[0, 5]$:** By the exact same monotonicity proof as in §6.1 applied to the finite sum $\sum_{n=0}^9 g_n(y)$, $s(y)$ is strictly increasing on $[0, \infty)$ (note that monotonicity of $s$, rather than of $S$, suffices here). Since $s(5) > 1$, for all $y \ge 5$ we have $s(y) \ge s(5) > 1$, hence $(1 - s(y))_+ = 0$. Using evenness of $S$ (which cancels the factor $2$ in $\frac{1}{2\pi}\int_{-\infty}^{\infty} = \frac{1}{\pi}\int_0^{\infty}$):
   $$A_1 = \frac{1}{\pi}\int_0^{\infty}\bigl(1 - S(y)\bigr)_+\,dy \le \frac{1}{\pi}\int_0^{\infty}\bigl(1 - s(y)\bigr)_+\,dy = \frac{1}{\pi}\int_0^5\bigl(1 - s(y)\bigr)_+\,dy.$$
3. **Left Riemann sum over 100 subintervals of width $1/20$:** Because $s$ is increasing on $[0, 5]$ and $x \mapsto \max(0, 1 - x)$ is nonincreasing, $h(y) := (1 - s(y))_+$ is nonincreasing and continuous on $[0, 5]$. Partitioning $[0, 5] = \bigcup_{j=0}^{99} [j/20, (j+1)/20]$, on each subinterval $[j/20, (j+1)/20]$ of length $1/20$ we have $h(y) \le h(j/20)$, so
   $$\int_0^5 h(y)\,dy = \sum_{j=0}^{99}\int_{j/20}^{(j+1)/20} h(y)\,dy \le \frac{1}{20}\sum_{j=0}^{99} h(j/20) = \frac{1}{20}\sum_{j=0}^{99}\bigl(1 - s(j/20)\bigr)_+.$$
4. **Replacing $\pi$ by $157/50$:** Because $\Sigma := \frac{1}{20}\sum_{j=0}^{99}(1 - s(j/20))_+ > 0$ (already the $j=0$ term is $\frac{1}{20}(37/20) > 0$) and $0 < \frac{157}{50} < \pi \implies \frac{1}{\pi} < \frac{1}{157/50}$,
   $$A_1 \le \frac{\Sigma}{\pi} < \frac{\Sigma}{157/50} = \frac{1}{20\,(157/50)}\sum_{j=0}^{99}\bigl(1 - s(j/20)\bigr)_+ < \frac{23}{20}.$$
   **Gap check:** **No gap.** (Chapter 39 §SE4 was likewise checked by hand—confirming that $1/2 < \log 2 < 3/4$ and $3/4 < \log 3 < 3/2$ simultaneously exclude $2^3 = 8$ and $3^2 = 9$ from $(1, e^{3/2})$ and fix the shift radii $\kappa_{3/2}(\log 2) = \sqrt{2}/2$, $\kappa_{3/2}(\log 3) = \kappa_{3/2}(\log 4) = 1/2$, and confirming $\int_{3/4}^{3/2} e^{-3u/2}\,du + 2\int_{3/2}^{\infty} e^{-3u/2}\,du = \frac{2}{3}(e^{-9/8} + e^{-9/4})$.)

---

## 7. Numbered Notes for the Authors

1. **Incorrect failure count reported for `verify_chi4_arb.py --wrong` (`README.md` lines 34–35).**
   `README.md` states: *"the mass becomes 1.606 and the last two claims are reported False, as they should be."* Running `verify_chi4_arb.py --wrong` actually reports **three** of the four WC4 claims as `False`: claim 1 (`S(0) > -17/20` is `False`, since $S_{\text{wrong}}(0) \approx -3.9859$), claim 3 (`A1 < 23/20` is `False`), and claim 4 (`1 - L A1 > 2/25` is `False`), in addition to the fifth exploratory line at $L = \log 3$. Only claim 2 (`y1 < 5`) remains `True`.

2. **Incorrect mathematical explanation of the 99-point Riemann-sum Lean mutant (`README.md` lines 71–74).**
   `README.md` explains why `Finset.range 99` is accepted by writing: *"a shorter sum is a smaller number, so the inequality still holds; that 100 points of step 1/20 cover the support [0, 5] is part of the hypothesis `hA`."* Direct rational evaluation shows that $s(88/20) = 0.9996806387\dots < 1$ whereas $s(89/20) = 1.0105267675\dots > 1$. Consequently, $\max(0, 1 - s(j/20)) = 0$ for all $j \in \{89, 90, \dots, 99\}$. In particular, the $j = 99$ term ($y = 4.95$) is identically $0$, so the 99-point sum is **equal** to the 100-point sum ($R_{99} = R_{100}$), not strictly smaller, and $99$ steps of $1/20$ ($[0, 4.95]$) still cover the support $[0, 4.41]$ of $(1 - s)_+$. To genuinely illustrate that `Chi4WindowCore.lean` does not verify support coverage, the mutant must truncate to $\le 88$ points (e.g. `Finset.range 50` or `Finset.range 0`, as in Mutant D above).

3. **Chapter 33 comparison length ($L = 1$ vs. $L = \log 3$) and implicit $\beta = 1$ restriction in Remark 1 (`README.md` lines 38–39).**
   Remark 1 states that the mass argument *"gives a positive constant for every $L < 1/A_1 = 0.90413\dots$; it does not reach $L = \log 3$ (constant $-0.2151$), so it does not compete with the matrix certificate of Chapter 33."* Two precisions should be noted:
   - Chapter 33 (§SC3, line 43) executes its $\chi_4$ matrix certificate at **$L = 1$**, not $L = \log 3 \approx 1.0986$. At $L = 1$ and $\beta = 1$, $1 - A_1 \approx -0.1060 < 0$, so the conclusion that the mass bound does not reach Chapter 33's benchmark still holds.
   - The threshold $1/A_1 = 0.90413567\dots$ applies specifically to fixed plateau **$\beta = 1$**. Varying the free plateau $\beta > 0$ in WC2's zero-matrix mass bound $Q_\beta(f) \ge (\beta - L A_\beta)\|f\|_2^2$ increases the threshold to $\sup_{\beta > 0} \beta / A_\beta \approx 0.933$ (e.g., $\beta = 3/4$ gives $(3/4)/A_{3/4} \approx 0.93225$, and $\beta \approx 0.916$ improves the $L = 4/5$ constant from $0.1152$ to $\approx 0.1180$), still strictly below $L = 1$.

4. **Ball containment vs. exact rational equality in `verify_chi43_arb.py` (`verify_chi43_arb.py` line 30; `README.md` lines 82–83).**
   `verify_chi43_arb.py` imports `fmpq` on line 2, but `Q = lambda a, b: arb(fmpq(a, b))` converts every rational input into a 200-bit floating-point ball *before* arithmetic, and line 30 reports `"equals 57361/433000: True"` from `(low - Q(57361,433000)).contains(0) and (low-Q(57361,433000)).rad() < 1e-50`. Without computing `low` in `fmpq` (or invoking an explicit denominator bound), ball containment within $10^{-50}$ certifies proximity, not exact rational equality. Computing `low_q` in `fmpq` and testing `low_q == fmpq(57361, 433000)` is a two-line fix.

5. **Overstated hypothesis description in `Chi4WindowCore.lean` docstrings and omitted rational checks (`Chi4WindowCore.lean` lines 10, 37; `README.md` line 12).**
   `Chi4WindowCore.lean` lines 10 and 37 describe `chi4_window_positive` as keeping the analytic inputs *"as named hypotheses"* and *"with every analytic input stated as a hypothesis"*. In fact, `chi4_window_positive` takes a single collapsed numeric hypothesis `hA : A1 ≤ ((riemann : ℚ) : ℝ) / (20 * (157/50))` on an uninterpreted variable `A1 : ℝ` and does not depend on `s_five` (Mutant D). Moreover, `README.md` line 12 refers to *"the three exact rational inequalities"* of WC4, whereas `computations/check_chi4_window.py` verifies **seven** exact rational inequalities—the other four being the elementary series bounds for $157/50 < \pi < 22/7$, $\gamma < 29/50$, $\log(2\pi) < 46/25$ (justifying $-17/20$), and $\log 3 > 4/5$ (justifying prime-term vanishing on $L \le 4/5$, which is also not explicitly printed/checked in `verify_chi4_arb.py`).

6. **Self-certification hygiene in `verify_chi4_arb.py` and `verify_chi43_arb.py`.**
   - Neither script raises an `AssertionError` or exits with a nonzero return code when a check fails (`--wrong` exits with `rc = 0` in both scripts).
   - `verify_chi4_arb.py` line 36 extracts midpoints `y0 = arb(lo.mid()); y1 = arb(hi.mid())` after bisection without asserting `S(y0).real < 1 < S(y1).real`. At 120 iterations in 200-bit precision `lo` and `hi` happen to have exact dyadic midpoints (`rad = 0`) and bracket the root, so the enclosure is valid here, but stripping `.mid()` without re-verifying endpoint signs is unsafe if the iteration count or bracket is altered.
   - `verify_chi43_arb.py` line 28's `--wrong` perturbation adds `(1/2) * (1609/1000)` to `prime`, whereas if $p = 5$ were inside the window with $\kappa_L(\log 5) = 1/2$, its SE3 prime penalty $2 \frac{\log 5}{\sqrt{5}} \kappa_L(\log 5)$ would be $\frac{\log 5}{\sqrt{5}} \approx 0.7198$ (and $1609/1000 < \log 5$ is a lower bound rather than an upper bound). Both make the bound negative, so the negative control still trips, but the comment `# control: pretend 5 is in the window` is only heuristic.

7. **Invocation wording in `README.md` line 23.**
   ``Run from anywhere: `python3 verify_chi4_arb.py` `` means the script uses no working-directory-relative file I/O, but running from outside `research/independent/wc4-independent-verification/` requires passing the path to `verify_chi4_arb.py` and using a Python interpreter with `python-flint` installed (not bare system `python3` if `flint` lives in a dedicated virtualenv).

---

## 8. Contents of `second-verification/`

- [`REPORT.md`](REPORT.md) — this verification report.
- [`independent_recompute.py`](independent_recompute.py) — independent `mpmath` (80/120 decimal digits) and `fractions.Fraction` verifier for §WC4 and Chapter 39 §SE4.
- [`independent_recompute_output.txt`](independent_recompute_output.txt) — raw stdout of `independent_recompute.py`.
- [`rerun_scripts_output.txt`](rerun_scripts_output.txt) — raw stdout and return codes of `verify_chi4_arb.py` (default and `--wrong`), `verify_chi43_arb.py` (default and `--wrong`), `computations/check_chi4_window.py`, and `computations/check_shift_bound.py`.
- [`lean_compile_output.txt`](lean_compile_output.txt) — raw stdout and return code of `lc_leech.sh` on `Chi4WindowCore.lean`.
- [`run_lean_mutants.sh`](run_lean_mutants.sh) — sequential runner for the four custom Lean mutants in `/mnt/data/xdev-cache/chi4/agy/scratch/`.
- [`lean_mutants_output.txt`](lean_mutants_output.txt) — raw compiler diagnostics and return codes for all four custom Lean mutants.
