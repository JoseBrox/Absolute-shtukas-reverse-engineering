/-
Supporting verification for CP-117, inequality (9). Lean 4 core only (no Mathlib, no imports).

This file replays ONE step in the kernel: the final comparison of explicit integers printed by `sharpness.py`, Part B.
With  g = 118307831349829 / 10^15  (a rational lower bound of G(a0), a0 = 933/1000)
and   c = 2867779497368334 / 10^15 (a rational upper bound of C(F(a0), 0)),
the inequality  (606/25) * g > c  is, after clearing denominators,  606 * 118307831349829 > 25 * 2867779497368334.

What is NOT formalised here: that g and c are bounds of G(a0) and C(F(a0), 0). That part is the exact rational computation
of `sharpness.py` together with the prose of the README.
-/

theorem cp117_final_comparison : 25 * 2867779497368334 < 606 * 118307831349829 := by decide

/-- Sanity check that the comparison is not true for every constant: with 1211/50 = 24.22 it is false for these two integers. This says nothing about (9) at 24.22; that is Part A of `sharpness.py`. -/
theorem cp117_not_at_2422 : ¬ (50 * 2867779497368334 < 1211 * 118307831349829) := by decide

#print axioms cp117_final_comparison
#print axioms cp117_not_at_2422
