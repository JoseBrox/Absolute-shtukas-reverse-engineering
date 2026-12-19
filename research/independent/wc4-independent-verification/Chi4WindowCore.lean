/-
  Rational core of the chi_4 window certificate (JoseBrox/Absolute-shtukas-reverse-engineering, manuscript/28, WC4,
  base commit d430b32). Proposed 18 Dec 2026 by a language model (Claude, Anthropic) for SocrateAI Lab.
  Compiled 18 Dec 2026 with Lean v4.34.0-rc2 and Mathlib 85e3a25e006c35636f0e53b0e9296caca2685bc0 (rc 0; see README.md).

  First part (first version of the file): three of the exact rational inequalities of WC4
    (1) s(5) > 1                                    (support of w_1 inside [-5, 5])
    (2) (1 / (20 * 157/50)) * sum_{j<100} (1 - s(j/20))_+ < 23/20   (mass bound, left Riemann sum)
    (3) 1 - (4/5) * (23/20) = 2/25                  (final constant)
  Second part (added after the second verification): on rational y, s is even and nondecreasing on y >= 0, so
  1 < s(y) for |y| >= 5; the grid terms vanish from j = 89; pi > 157/50 from Mathlib; `chi4_window_constant` with
  the real pi and any L <= 4/5; the rational combination of the conductor-43 certificate and three of its inputs.
  What is NOT checked: S(y) >= s(y) (digamma series); that the mass (1/2pi) int (1-S)_+ is at most the left Riemann
  sum of (1-s)_+ over 20 pi (these two are the hypotheses on `A1` in `chi4_window_constant`); the
  Fourier/Cauchy-Schwarz step; the bounds on gamma, log(2 pi) and log 3 of computations/check_chi4_window.py.
  The final theorems use only `mass_bound`, `riemann_nonneg` and `pi_gt`: the lemmas on s (support, monotonicity,
  grid cutoff) are proved alongside and are not premises of the final statement.
  The file contains no unfinished proof, no native evaluation and no added axiom.
-/
import Mathlib

namespace SocrateAI.Chi4Window

/-- The explicit lower symbol of WC4, in rationals: s(y) = -17/20 + sum_{n<10} (y/2)^2 / ((n+3/4)((n+3/4)^2+(y/2)^2)). -/
def s (y : ℚ) : ℚ :=
  -17/20 + ∑ n ∈ Finset.range 10,
    (y/2)^2 / (((n : ℚ) + 3/4) * (((n : ℚ) + 3/4)^2 + (y/2)^2))

/-- (1) The lower symbol exceeds 1 at y = 5. -/
theorem s_five : 1 < s 5 := by
  unfold s; simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num

/-- The left Riemann sum of (1 - s)_+ on [0, 5] with step 1/20. -/
def riemann : ℚ := ∑ j ∈ Finset.range 100, max 0 (1 - s ((j : ℚ) / 20))

/-- (2) The mass bound, with pi replaced by its lower bound 157/50. -/
theorem mass_bound : riemann / (20 * (157/50)) < 23/20 := by
  decide +kernel

/-- (3) The final constant. -/
theorem final_constant : (1 : ℚ) - (4/5) * (23/20) = 2/25 := by norm_num

/-- Linear-arithmetic step only: if `A1` is at most the Riemann-sum bound, the constant exceeds 2/25. The hypothesis
    `hA` stands for the whole analytic argument (A1 is meant to be the true mass (1/2π)∫(1-S)_+). -/
theorem chi4_window_positive (A1 : ℝ) (hA : A1 ≤ ((riemann : ℚ) : ℝ) / (20 * (157/50))) :
    (2 : ℝ)/25 < 1 - (4/5) * A1 := by
  have h2 : ((riemann : ℚ) : ℝ) / (20 * (157/50)) < 23/20 := by
    have h := (Rat.cast_lt (K := ℝ)).mpr mass_bound
    push_cast at h
    exact h
  linarith

/-! ### Additions after the second verification

On rational `y`: `s` is even and nondecreasing on `y ≥ 0`, hence `1 < s y` for every `|y| ≥ 5` (from `s_five`);
the grid terms vanish from `j = 89` on. `π > 157/50` is taken from Mathlib, and the final statement uses the real
`π`, any length `L ≤ 4/5`, and a mass bounded by the Riemann sum. The lemmas on `s` are not premises of the final
statement: they are the rational facts the analytic argument relies on, proved next to it. -/

theorem s_neg (y : ℚ) : s (-y) = s y := by
  unfold s; simp only [neg_div, neg_sq]

theorem term_mono (c : ℚ) (hc : 0 < c) {t u : ℚ} (htu : t ≤ u) (ht : 0 ≤ t) :
    t / (c * (c ^ 2 + t)) ≤ u / (c * (c ^ 2 + u)) := by
  have hu : 0 ≤ u := le_trans ht htu
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_nonneg (sub_nonneg.2 htu) (pow_pos hc 3).le]

/-- `s` is nondecreasing on the nonnegative rationals. -/
theorem s_mono {x y : ℚ} (hx : 0 ≤ x) (hxy : x ≤ y) : s x ≤ s y := by
  unfold s
  have hsq : (x / 2) ^ 2 ≤ (y / 2) ^ 2 := pow_le_pow_left₀ (by linarith) (by linarith) 2
  have hterm : ∀ n : ℕ, (x / 2) ^ 2 / (((n : ℚ) + 3/4) * (((n : ℚ) + 3/4) ^ 2 + (x / 2) ^ 2))
      ≤ (y / 2) ^ 2 / (((n : ℚ) + 3/4) * (((n : ℚ) + 3/4) ^ 2 + (y / 2) ^ 2)) := by
    intro n
    have hc : (0 : ℚ) < (n : ℚ) + 3/4 := by
      have : (0 : ℚ) ≤ (n : ℚ) := Nat.cast_nonneg n
      linarith
    exact term_mono _ hc hsq (sq_nonneg _)
  have hsum := Finset.sum_le_sum (s := Finset.range 10) fun n _ => hterm n
  linarith

/-- The lower symbol exceeds 1 outside (-5, 5): with S ≥ s this is the support claim of WC4. -/
theorem one_lt_s_of_five_le_abs (y : ℚ) (h : 5 ≤ |y|) : 1 < s y := by
  rcases abs_cases y with ⟨ha, _⟩ | ⟨ha, _⟩
  · rw [ha] at h; exact lt_of_lt_of_le s_five (s_mono (by norm_num) h)
  · rw [ha] at h; rw [← s_neg]; exact lt_of_lt_of_le s_five (s_mono (by norm_num) h)

/-- The grid point 89/20 is already beyond the root, 88/20 is not: the terms j ≥ 89 of `riemann` vanish. -/
theorem s_grid_89 : 1 < s (89/20) := by
  unfold s; simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num

theorem s_grid_88 : s (88/20) < 1 := by
  unfold s; simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num

theorem riemann_term_zero (j : ℕ) (hj : 89 ≤ j) : max 0 (1 - s ((j : ℚ) / 20)) = 0 := by
  have h1 : (89 : ℚ) / 20 ≤ (j : ℚ) / 20 := by
    have : (89 : ℚ) ≤ (j : ℚ) := by exact_mod_cast hj
    linarith
  have h2 : 1 < s ((j : ℚ) / 20) := lt_of_lt_of_le s_grid_89 (s_mono (by norm_num) h1)
  exact max_eq_left (by linarith)

theorem riemann_nonneg : 0 ≤ riemann := Finset.sum_nonneg fun _ _ => le_max_left _ _

/-- π > 157/50, from Mathlib's `Real.pi_gt_d2`. -/
theorem pi_gt : (157 : ℝ) / 50 < Real.pi := by
  have := Real.pi_gt_d2; norm_num at this ⊢; linarith

/-- Final arithmetic step with the real π and any window length L ≤ 4/5. The two hypotheses on `A1` are the
    analytic content of WC4 (A1 is meant to be the mass (1/2π)∫(1-S)_+, bounded by the left Riemann sum). -/
theorem chi4_window_constant (A1 L : ℝ) (hA0 : 0 ≤ A1) (hA : A1 ≤ ((riemann : ℚ) : ℝ) / (20 * Real.pi))
    (hL : L ≤ 4/5) : (2 : ℝ)/25 < 1 - L * A1 := by
  have hr : (0 : ℝ) ≤ ((riemann : ℚ) : ℝ) := by exact_mod_cast riemann_nonneg
  have h1 : ((riemann : ℚ) : ℝ) / (20 * Real.pi) ≤ ((riemann : ℚ) : ℝ) / (20 * (157/50)) :=
    div_le_div_of_nonneg_left hr (by norm_num) (by linarith [pi_gt])
  have h2 : ((riemann : ℚ) : ℝ) / (20 * (157/50)) < 23/20 := by
    have h := (Rat.cast_lt (K := ℝ)).mpr mass_bound
    push_cast at h
    exact h
  have h3 : L * A1 ≤ 4/5 * A1 := mul_le_mul_of_nonneg_right hL hA0
  linarith

/-! ### Conductor 43 (manuscript/39): the rational combination, and the inputs available in Mathlib -/

theorem chi43_combination :
    ((94 : ℚ)/25 - 573/500 - 29/50 + 157/100 - 3 * (347/500)) + 2/3 * (81/250 + 21/200)
      - (3/2 * (347/500) + (1099/1000) / (433/250)) = 57361/433000 := by norm_num

theorem chi43_gt_eighth : (1 : ℚ)/8 < 57361/433000 := by norm_num

theorem chi43_half_pi : (157 : ℝ)/100 < Real.pi / 2 := by linarith [pi_gt]

theorem chi43_log_two : (1 : ℝ)/2 < Real.log 2 ∧ Real.log 2 < 347/500 := by
  constructor
  · have := Real.log_two_gt_d9; norm_num at this ⊢; linarith
  · have := Real.log_two_lt_d9; norm_num at this ⊢; linarith

theorem chi43_sqrt_three : (433 : ℝ)/250 < Real.sqrt 3 := by
  rw [Real.lt_sqrt (by norm_num)]; norm_num



end SocrateAI.Chi4Window

#print axioms SocrateAI.Chi4Window.s_five
#print axioms SocrateAI.Chi4Window.mass_bound
#print axioms SocrateAI.Chi4Window.final_constant
#print axioms SocrateAI.Chi4Window.chi4_window_positive
#print axioms SocrateAI.Chi4Window.s_neg
#print axioms SocrateAI.Chi4Window.term_mono
#print axioms SocrateAI.Chi4Window.riemann_nonneg
#print axioms SocrateAI.Chi4Window.s_mono
#print axioms SocrateAI.Chi4Window.one_lt_s_of_five_le_abs
#print axioms SocrateAI.Chi4Window.s_grid_89
#print axioms SocrateAI.Chi4Window.s_grid_88
#print axioms SocrateAI.Chi4Window.riemann_term_zero
#print axioms SocrateAI.Chi4Window.pi_gt
#print axioms SocrateAI.Chi4Window.chi4_window_constant
#print axioms SocrateAI.Chi4Window.chi43_combination
#print axioms SocrateAI.Chi4Window.chi43_gt_eighth
#print axioms SocrateAI.Chi4Window.chi43_half_pi
#print axioms SocrateAI.Chi4Window.chi43_log_two
#print axioms SocrateAI.Chi4Window.chi43_sqrt_three
