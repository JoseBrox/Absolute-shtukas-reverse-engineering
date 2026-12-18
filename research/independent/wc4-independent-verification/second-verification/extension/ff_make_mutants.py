"""First-filter verifier: build mutants of Chi4WindowCore.lean as copies under a scratch directory.
Usage: python3 -I ff_make_mutants.py <Chi4WindowCore.lean> <scratch dir>.  The reviewed file is only read."""
import sys, pathlib
src = pathlib.Path(sys.argv[1]).read_text()
out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
EXTRA = """
#print axioms SocrateAI.Chi4Window.term_mono
#print axioms SocrateAI.Chi4Window.riemann_nonneg
#print axioms SocrateAI.Chi4Window.s
#print axioms SocrateAI.Chi4Window.riemann

namespace FFProbe
open SocrateAI.Chi4Window
/-- hA0 is necessary in `chi4_window_constant` (because L has no lower bound). -/
theorem hA0_needed : ¬ (∀ A1 L : ℝ, A1 ≤ ((riemann : ℚ) : ℝ) / (20 * Real.pi) → L ≤ 4/5 → (2 : ℝ)/25 < 1 - L * A1) := by
  intro h
  have hr : (0 : ℝ) ≤ ((riemann : ℚ) : ℝ) := by exact_mod_cast riemann_nonneg
  have hq : (0 : ℝ) ≤ ((riemann : ℚ) : ℝ) / (20 * Real.pi) := div_nonneg hr (by positivity)
  have := h (-2) (-2) (by linarith) (by norm_num)
  norm_num at this
/-- the mass bound is not vacuous: the Riemann sum is at least its j = 0 term 37/20. -/
theorem riemann_ge : (37 : ℚ)/20 ≤ riemann := by decide +kernel
/-- s_mono fails without 0 ≤ x. -/
theorem s_mono_needs_nonneg : ¬ (∀ x y : ℚ, x ≤ y → s x ≤ s y) := by
  intro h
  have h1 := h (-5) 0 (by norm_num)
  have h2 : s 0 = -17/20 := by unfold s; simp
  have h3 : s (-5) = s 5 := s_neg 5
  have h4 := s_five
  linarith
end FFProbe
#print axioms FFProbe.hA0_needed
#print axioms FFProbe.riemann_ge
#print axioms FFProbe.s_mono_needs_nonneg
"""
M = {
 "M00_control_unmutated_plus_probes": [],
 "M01_s_grid_89_at_88": [("theorem s_grid_89 : 1 < s (89/20)", "theorem s_grid_89 : 1 < s (88/20)")],
 "M02_pi_gt_22_7": [("theorem pi_gt : (157 : ℝ) / 50 < Real.pi", "theorem pi_gt : (22 : ℝ) / 7 < Real.pi")],
 "M03_constant_L_9_10": [("    (hL : L ≤ 4/5) : (2 : ℝ)/25 < 1 - L * A1", "    (hL : L ≤ 9/10) : (2 : ℝ)/25 < 1 - L * A1")],
 "M04_constant_without_hA0": [("(A1 L : ℝ) (hA0 : 0 ≤ A1) (hA :", "(A1 L : ℝ) (hA :")],
 "M05_log_two_693": [("Real.log 2 < 347/500 := by", "Real.log 2 < 693/1000 := by")],
 "M06_sqrt_three_1733": [("(433 : ℝ)/250 < Real.sqrt 3", "(1733 : ℝ)/1000 < Real.sqrt 3")],
 "M07_s_mono_without_nonneg": [("theorem s_mono {x y : ℚ} (hx : 0 ≤ x) (hxy : x ≤ y)", "theorem s_mono {x y : ℚ} (hxy : x ≤ y)")],
 "M08_support_from_abs_4": [("(y : ℚ) (h : 5 ≤ |y|) : 1 < s y", "(y : ℚ) (h : 4 ≤ |y|) : 1 < s y")],
 "M09_combination_57362": [("= 57361/433000 := by norm_num", "= 57362/433000 := by norm_num")],
 "M10_term_zero_from_88": [("(j : ℕ) (hj : 89 ≤ j) :", "(j : ℕ) (hj : 88 ≤ j) :"),
                           ("have h1 : (89 : ℚ) / 20 ≤", "have h1 : (88 : ℚ) / 20 ≤"),
                           ("have : (89 : ℚ) ≤ (j : ℚ)", "have : (88 : ℚ) ≤ (j : ℚ)")],
 "M11_gt_eighth_2_15": [("theorem chi43_gt_eighth : (1 : ℚ)/8 <", "theorem chi43_gt_eighth : (2 : ℚ)/15 <")],
 "M12_half_pi_1571": [("(157 : ℝ)/100 < Real.pi / 2", "(1571 : ℝ)/1000 < Real.pi / 2")],
 "M13_term_mono_without_hc": [("theorem term_mono (c : ℚ) (hc : 0 < c) {t u : ℚ}", "theorem term_mono (c : ℚ) {t u : ℚ}")],
 "M14_constant_hA_with_157_50_only_L_1": [("    (hL : L ≤ 4/5) : (2 : ℝ)/25 < 1 - L * A1", "    (hL : L ≤ 1) : (2 : ℝ)/25 < 1 - L * A1")],
 "M15_constant_conclusion_3_25": [("    (hL : L ≤ 4/5) : (2 : ℝ)/25 < 1 - L * A1", "    (hL : L ≤ 4/5) : (3 : ℝ)/25 < 1 - L * A1")],
 "M16_s_grid_88_at_89": [("theorem s_grid_88 : s (88/20) < 1", "theorem s_grid_88 : s (89/20) < 1")],
 "M17_log_two_lower_694": [("(1 : ℝ)/2 < Real.log 2 ∧", "(694 : ℝ)/1000 < Real.log 2 ∧")],
}
for name, reps in M.items():
    t = src
    for a, b in reps:
        assert t.count(a) == 1, (name, a, t.count(a))
        t = t.replace(a, b)
    if name.startswith("M00"):
        t += EXTRA
    (out / (name + ".lean")).write_text(t)
    print("wrote", name)
