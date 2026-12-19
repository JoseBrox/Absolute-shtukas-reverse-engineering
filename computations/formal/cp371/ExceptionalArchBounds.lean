import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace CP371Audit

def firstSq (b x y : ℝ) : ℝ := (1 + b*x)^2 + (b*y)^2
def thirdSq (b x y : ℝ) : ℝ := b^2*((x-1)^2+y^2)

theorem weighted_identity (b x y : ℝ) :
    b * firstSq b x y + thirdSq b x y =
      (b+1)*(b+b^2*(x^2+y^2)) := by
  unfold firstSq thirdSq
  ring

theorem discriminant_bound (b r : ℝ) (hb : 0 < b) (hdisc : 1 ≤ 4*b^3) :
    r ≤ b + b^2*r^2 := by
  have hp : 0 < 4*b^2 := by positivity
  have hnon : 0 ≤ 4*b^2*(b+b^2*r^2-r) := by
    calc
      0 ≤ (2*b^2*r-1)^2+(4*b^3-1) :=
        add_nonneg (sq_nonneg _) (sub_nonneg.mpr hdisc)
      _ = 4*b^2*(b+b^2*r^2-r) := by ring
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right hnon hp)

theorem weighted_certificate (b x y r : ℝ) (hb : 0 < b) (hdisc : 1 ≤ 4*b^3)
    (hr : r^2 = x^2+y^2) : r ≤ max (firstSq b x y) (thirdSq b x y) := by
  have hsum : (b+1)*(b+b^2*r^2) ≤ (b+1)*max (firstSq b x y) (thirdSq b x y) := by
    rw [hr, ← weighted_identity]
    calc
      b * firstSq b x y + thirdSq b x y ≤
          b * max (firstSq b x y) (thirdSq b x y) + max (firstSq b x y) (thirdSq b x y) :=
        add_le_add (mul_le_mul_of_nonneg_left (le_max_left _ _) hb.le) (le_max_right _ _)
      _ = _ := by ring
  exact (discriminant_bound b r hb hdisc).trans (le_of_mul_le_mul_left hsum (by linarith))

theorem exceptional_complex (a : ℝ) (ha : 2 ≤ a) (z : ℂ) :
    ‖z‖ ≤ max (Complex.normSq (1 + (a/(a+1)) • z))
                (Complex.normSq ((a/(a+1)) • (z-1))) := by
  let b := a/(a+1)
  have hp : 0 < a+1 := by linarith
  have hb : (2/3:ℝ) ≤ b := (le_div_iff₀ hp).2 (by linarith)
  have hb0 : 0 < b := lt_of_lt_of_le (by norm_num) hb
  have hc : 1 ≤ 4*b^3 := by
    calc
      1 ≤ 4*(2/3:ℝ)^3 := by norm_num
      _ ≤ 4*b^3 := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by norm_num) hb 3) (by norm_num)
  have hz : ‖z‖^2 = z.re^2+z.im^2 := by
    rw [Complex.sq_norm, Complex.normSq_apply]
    ring
  change ‖z‖ ≤ max (Complex.normSq (1 + b • z)) (Complex.normSq (b • (z-1)))
  have h1 : Complex.normSq (1 + b • z) = firstSq b z.re z.im := by
    simp [firstSq, Complex.normSq_apply, Complex.add_re, Complex.add_im ]
    ring
  have h2 : Complex.normSq (b • (z-1)) = thirdSq b z.re z.im := by
    simp [thirdSq, Complex.normSq_apply, Complex.sub_re, Complex.sub_im ]
    ring
  rw [h1,h2]
  exact weighted_certificate b z.re z.im ‖z‖ hb0 hc hz

noncomputable def tinyFirst (x y : ℝ) : ℝ := (x+1/2)^2+y^2
noncomputable def tinyThird (x y : ℝ) : ℝ := ((x-2)^2+y^2)/4

theorem tiny_identity (x y : ℝ) :
    (tinyFirst x y+tinyThird x y)/2 = (5/8:ℝ)*(1+x^2+y^2) := by
  unfold tinyFirst tinyThird
  ring

theorem tiny_certificate (x y r : ℝ) (hr : r^2 = x^2+y^2) :
    r ≤ max (tinyFirst x y) (tinyThird x y) := by
  have h0 : r ≤ (tinyFirst x y+tinyThird x y)/2 := by
    rw [tiny_identity]
    nlinarith [sq_nonneg (r-1)]
  have hmax : (tinyFirst x y+tinyThird x y)/2 ≤ max (tinyFirst x y) (tinyThird x y) := by
    linarith [le_max_left (tinyFirst x y) (tinyThird x y),
              le_max_right (tinyFirst x y) (tinyThird x y)]
  exact h0.trans hmax

theorem tiny_complex (z : ℂ) :
    ‖z‖ ≤ max (Complex.normSq (z + ((1/2:ℝ):ℂ)))
                (Complex.normSq ((1/2:ℝ) • (z - ((2:ℝ):ℂ)))) := by
  have hz : ‖z‖^2 = z.re^2+z.im^2 := by
    rw [Complex.sq_norm, Complex.normSq_apply]
    ring
  have h1 : Complex.normSq (z + ((1/2:ℝ):ℂ)) = tinyFirst z.re z.im := by
    simp [tinyFirst, Complex.normSq_apply, Complex.add_re, Complex.add_im ]
    ring
  have h2 : Complex.normSq ((1/2:ℝ) • (z - ((2:ℝ):ℂ))) = tinyThird z.re z.im := by
    simp [tinyThird, Complex.normSq_apply, Complex.sub_re, Complex.sub_im ]
    ring
  rw [h1,h2]
  exact tiny_certificate z.re z.im ‖z‖ hz

theorem sqrt_le_max_norm {r : ℝ} {w z : ℂ}
    (h : r ≤ max (Complex.normSq w) (Complex.normSq z)) :
    Real.sqrt r ≤ max ‖w‖ ‖z‖ := by
  rcases le_total ‖w‖ ‖z‖ with hz | hw
  · have hs : Complex.normSq w ≤ Complex.normSq z := by
      simpa only [Complex.normSq_eq_norm_sq] using
        pow_le_pow_left₀ (norm_nonneg w) hz 2
    rw [max_eq_right hz]
    apply (Real.sqrt_le_left (norm_nonneg z)).2
    rw [Complex.sq_norm, ← max_eq_right hs]
    exact h
  · have hs : Complex.normSq z ≤ Complex.normSq w := by
      simpa only [Complex.normSq_eq_norm_sq] using
        pow_le_pow_left₀ (norm_nonneg z) hw 2
    rw [max_eq_left hw]
    apply (Real.sqrt_le_left (norm_nonneg w)).2
    rw [Complex.sq_norm, ← max_eq_left hs]
    exact h

theorem exceptional_arch_lower (a : ℝ) (ha : 2 ≤ a) (z : ℂ) :
    Real.sqrt ‖z‖ ≤ max ‖1 + (a/(a+1)) • z‖ ‖(a/(a+1)) • (z-1)‖ :=
  sqrt_le_max_norm (exceptional_complex a ha z)

theorem tiny_arch_lower (z : ℂ) :
    Real.sqrt ‖z‖ ≤ max ‖z + ((1/2:ℝ):ℂ)‖ ‖(1/2:ℝ) • (z - ((2:ℝ):ℂ))‖ :=
  sqrt_le_max_norm (tiny_complex z)

#print axioms CP371Audit.exceptional_arch_lower
#print axioms CP371Audit.tiny_arch_lower
#print axioms CP371Audit.weighted_identity
#print axioms CP371Audit.weighted_certificate
#print axioms CP371Audit.exceptional_complex
#print axioms CP371Audit.tiny_identity
#print axioms CP371Audit.tiny_complex
end CP371Audit
