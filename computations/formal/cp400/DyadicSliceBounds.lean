import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic

/-! Ordered arithmetic for CP400's first dyadic cut and CP401's rational
brackets. The log bounds and their use on a released curve are not
formalized here. -/

namespace CP400401

def interiorDepths (d : ℝ) : Set ℕ :=
  {j | ∃ k : ℕ, 0 < (k : ℝ)/(2:ℝ)^j ∧ (k:ℝ)/(2:ℝ)^j < d}

theorem first_dyadic_depth (d : ℝ) (n : ℕ)
    (lo : 1/(2:ℝ)^(n+1) < d) (hi : d < 1/(2:ℝ)^n) :
    IsLeast (interiorDepths d) (n+1) := by
  refine ⟨?_,?_⟩
  · exact ⟨1, by norm_num, by simpa using lo⟩
  intro j hj
  rcases hj with ⟨k,hk,hjk⟩
  by_contra! hl
  have hjn : j ≤ n := by omega
  have hpow : (2:ℝ)^j ≤ (2:ℝ)^n := pow_le_pow_right₀ (by norm_num) hjn
  have hfrac := one_div_le_one_div_of_le (show 0 < (2:ℝ)^j by positivity) hpow
  have hkpos : 0 < k := by
    by_contra! h
    have hzero : k=0 := by omega
    simp [hzero] at hk
  have hkcast : (1:ℝ) ≤ k := by exact_mod_cast (show 1 ≤ k by omega)
  have hf := div_le_div_of_nonneg_right hkcast (show 0 ≤ (2:ℝ)^j by positivity)
  linarith

theorem rational_source_bracket {q U : ℝ}
    (hq : 0<q) (hsmall : q≤1/8) (hl : 1+q<U) (hu : U≤4/3) :
    q/2 < (q/U)/(1+q/U) ∧ (q/U)/(1-q/U)<q := by
  have hU : 0 < U := by linarith
  have hp : 0 < U+q := by positivity
  have hm : 0 < U-q := by linarith
  have hplus : (q/U)/(1+q/U)=q/(U+q) := by
    field_simp [ne_of_gt hU, ne_of_gt hp]
  have hminus : (q/U)/(1-q/U)=q/(U-q) := by
    field_simp [ne_of_gt hU, ne_of_gt hm]
  rw [hplus,hminus]
  constructor
  · have hs : U+q<2 := by linarith
    have hh := div_lt_div_of_pos_left hq hp hs
    simpa using hh
  · rw [div_lt_iff₀ hm]
    have hgt : 1<U-q := by linarith
    simpa using (mul_lt_mul_of_pos_left hgt hq)

def cubic (w : ℝ) := -6*w^3+4*w^2+10*w+8

theorem cubic_numerator (w : ℝ) (hL : (7:ℝ)/5≤w) (hU : w≤(7:ℝ)/4) :
    (179:ℝ)/32≤cubic w := by
  have hN : 0≤w := by linarith
  have hp : 0≤((7:ℝ)/4-w)*(6*w^2+(13:ℝ)/2*w+(11:ℝ)/8) := by
    apply mul_nonneg (by linarith)
    positivity
  calc
    (179:ℝ)/32 ≤ (179:ℝ)/32+((7:ℝ)/4-w)*(6*w^2+(13:ℝ)/2*w+(11:ℝ)/8) := by linarith
    _ = cubic w := by unfold cubic; ring

def G (w : ℚ) : ℚ := 1+((w-1)/(w+1))^2/2
def z (x : ℚ) : ℚ := (x-1)/(x+1)
def logLo (x : ℚ) : ℚ := 2*(z x+(z x)^3/3)
def logHi (x : ℚ) : ℚ := logLo x + 2*(z x)^5/(5*(1-(z x)^2))

theorem endpoint_intervals :
    logHi (G (1431/1000))<1/64 ∧ 1/64<logLo (G (179/125)) ∧
    logHi (G (1673/1000))<1/32 ∧ 1/32<logLo (G (837/500)) := by
  norm_num [G,logLo,logHi,z]

theorem signed_minimum_fixture :
    (0:ℚ)<297/4000+1/64-(16/255)*(179/125) ∧
    (0:ℚ)<297/4000+1/32-(16/255)*(837/500) ∧
    (297:ℚ)/4000+logHi (51/50)-8/85<0 ∧
    (0:ℚ)<93/1250+logLo (51/50)-8/85 ∧
    (0:ℚ)<297/4000+1/64-(16/255)/(1431/1000) := by
  norm_num [logLo,logHi,z]

end CP400401

#print axioms CP400401.first_dyadic_depth
#print axioms CP400401.rational_source_bracket
#print axioms CP400401.cubic_numerator
#print axioms CP400401.endpoint_intervals
#print axioms CP400401.signed_minimum_fixture
