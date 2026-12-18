/-
  Rational core of the chi_4 window certificate (JoseBrox/Absolute-shtukas-reverse-engineering, manuscript/28, WC4,
  base commit d430b32). Proposed 18 Dec 2026 by a language model (Claude, Anthropic) for SocrateAI Lab.
  Compiled 18 Dec 2026 with Lean v4.34.0-rc2 and Mathlib 85e3a25e006c35636f0e53b0e9296caca2685bc0 (rc 0; see README.md).

  What this file checks in the kernel: three of the exact rational inequalities of WC4 (the elementary bounds on
  pi, gamma, log(2 pi) and log 3 verified by computations/check_chi4_window.py are NOT covered here)
    (1) s(5) > 1                                    (support of w_1 inside [-5, 5])
    (2) (1 / (20 * 157/50)) * sum_{j<100} (1 - s(j/20))_+ < 23/20   (mass bound, left Riemann sum)
    (3) 1 - (4/5) * (23/20) = 2/25                  (final constant)
  What it does NOT check (the analytic inputs; they are collapsed into the single hypothesis `hA` of
  `chi4_window_positive`, whose variable `A1` is otherwise unconstrained, and `s_five` is not used there):
    S(y) >= s(y) (digamma series), S increasing on y >= 0, pi > 157/50, the Fourier/Cauchy-Schwarz step.
  No `sorry`, no `native_decide`, no new axiom.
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

end SocrateAI.Chi4Window

#print axioms SocrateAI.Chi4Window.s_five
#print axioms SocrateAI.Chi4Window.mass_bound
#print axioms SocrateAI.Chi4Window.final_constant
#print axioms SocrateAI.Chi4Window.chi4_window_positive
