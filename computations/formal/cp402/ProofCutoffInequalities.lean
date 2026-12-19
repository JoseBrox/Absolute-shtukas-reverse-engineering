import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Conditional numerical and logarithmic inequalities from the
declared height and box data in CP402; not the source theorem. -/

namespace CP402ProofCutoff

theorem cubicVolume (p : ℝ) (hp : 0 < p) :
    (21 : ℝ)^3 * (64 * p) < 2^28 * p / 400 := by
  have hc : (21 : ℝ)^3 * 64 < 2^28 / 400 := by norm_num
  nlinarith [mul_pos (sub_pos.mpr hc) hp]

theorem cubicCoefficient (p : ℝ) (hp : 0 < p) :
    3 * (32 / 7 : ℝ) * (2^29 * p) < 2^33 * p := by
  have hc : 3 * (32 / 7 : ℝ) * 2^29 < 2^33 := by norm_num
  nlinarith [mul_pos (sub_pos.mpr hc) hp]

theorem quadraticRawHeight (p v F : ℝ) (hp : 0 < p) (hv0 : 0 ≤ v)
    (hv : v < 1352 * p) (hF : F ≤ 8 * v^2) :
    F < (4096 * p)^2 := by
  have hs : v^2 < (1352 * p)^2 := by
    nlinarith [mul_pos (sub_pos.mpr hv) (show 0 < 1352 * p + v by positivity)]
  have hc : (8 : ℝ) * 1352^2 < 4096^2 := by norm_num
  nlinarith [mul_pos (sub_pos.mpr hc) (pow_pos hp 2)]

theorem cubicRawHeight (p v F : ℝ) (hp : 0 < p) (hv0 : 0 ≤ v)
    (hv : v < 2^29 * p) (hF : F ≤ 24 * v^2) :
    F < 2^63 * p^2 := by
  have hs : v^2 < (2^29 * p)^2 := by
    nlinarith [mul_pos (sub_pos.mpr hv) (show 0 < (2 : ℝ)^29 * p + v by positivity)]
  have hc : (24 : ℝ) * 2^58 < 2^63 := by norm_num
  nlinarith [mul_pos (sub_pos.mpr hc) (pow_pos hp 2)]

theorem cubicRawNorm (p v s t : ℝ) (hp : (2 : ℝ)^28 < p)
    (hv0 : 0 < v) (hv : v < 2^29 * p)
    (hs0 : 0 < s) (hs : s < 1/2) (_ht0 : 0 < t) (ht : t < 11/20) :
    v * s * t < p^2 := by
  have ht1 : t < 1 := by linarith
  have hst : s*t < 1/2 := by
    calc
      s*t < s*1 := mul_lt_mul_of_pos_left ht1 hs0
      _ = s := by ring
      _ < 1/2 := hs
  have h1 : v*(s*t) < v*(1/2) := mul_lt_mul_of_pos_left hst hv0
  have h2 : v*(1/2) < (2^29*p)*(1/2) := mul_lt_mul_of_pos_right hv (by norm_num)
  have h3 : (2:ℝ)^28*p < p*p := mul_lt_mul_of_pos_right hp (by positivity)
  nlinarith

theorem quadraticCap (h l z t : ℝ)
    (ht : 0 ≤ t) (hh : h ≤ l + 12*z) (hl : 12*t*z < l) :
    t/(t+1) * h < l := by
  have hd : 0 < t+1 := by positivity
  have hprod := mul_le_mul_of_nonneg_left hh ht
  rw [div_mul_eq_mul_div, div_lt_iff₀ hd]
  nlinarith

theorem cubicCap (h l z t : ℝ)
    (ht : 0 ≤ t) (hz : 0 ≤ z)
    (hh : h ≤ 2/3*l + 21*z) (hl : 32*t*z < l) :
    t/(t+1) * h < 2/3*l := by
  have hd : 0 < t+1 := by positivity
  have hprod := mul_le_mul_of_nonneg_left hh ht
  have hnon := mul_nonneg ht hz
  rw [div_mul_eq_mul_div, div_lt_iff₀ hd]
  nlinarith

theorem logarithmicGate (d n A : ℕ) (D p : ℝ) (hd : 0 < (d : ℝ))
    (hD : 0 < D) (hc : D * Real.exp 1 ≤ (2 : ℝ)^n)
    (hp : (2 : ℝ)^(n*(d*A)) < p) :
    (A : ℝ) * (1 + Real.log D) < Real.log p / (d : ℝ) := by
  have hP := pow_le_pow_left₀ (show 0 ≤ D * Real.exp 1 by positivity) hc (d*A)
  rw [← pow_mul] at hP
  have hh := Real.log_lt_log (show 0 < (D * Real.exp 1)^(d*A) by positivity) (hP.trans_lt hp)
  rw [Real.log_pow, Real.log_mul hD.ne' (Real.exp_ne_zero _), Real.log_exp] at hh
  push_cast at hh
  exact (lt_div_iff₀ hd).2 (by simpa [add_comm, mul_comm, mul_left_comm, mul_assoc] using hh)

theorem quadraticLogGate (A : ℕ) (p : ℝ) (hp : (2 : ℝ)^(10*A) < p) :
    (A : ℝ) * (1 + Real.log 8) < Real.log p / 2 := by
  have hc : (8 : ℝ) * Real.exp 1 ≤ (2 : ℝ)^5 := by
    norm_num
    linarith [Real.exp_one_lt_three]
  exact logarithmicGate 2 5 A 8 p (by norm_num) (by norm_num) hc
    (by simpa only [← Nat.mul_assoc] using hp)

theorem cubicLogGate (A : ℕ) (p : ℝ) (hp : (2 : ℝ)^(24*A) < p) :
    (A : ℝ) * (1 + Real.log 49) < Real.log p / 3 := by
  have hc : (49 : ℝ) * Real.exp 1 ≤ (2 : ℝ)^8 := by
    norm_num
    linarith [Real.exp_one_lt_three]
  exact logarithmicGate 3 8 A 49 p (by norm_num) (by norm_num) hc
    (by simpa only [← Nat.mul_assoc] using hp)

theorem quadraticLogHeight (h p : ℝ) (hp : 0 < p)
    (hh : Real.exp (2*h) < (4096*p)^2) :
    h < Real.log p + 12*Real.log 2 := by
  have hL := Real.log_lt_log (Real.exp_pos _) hh
  rw [Real.log_exp, Real.log_pow, Real.log_mul (by norm_num) hp.ne'] at hL
  have hc : Real.log 4096 = 12 * Real.log 2 := by
    rw [show (4096 : ℝ) = 2^12 by norm_num, Real.log_pow]
    norm_num
  rw [hc] at hL
  norm_num at hL
  linarith

theorem cubicLogHeight (h p : ℝ) (hp : 0 < p)
    (hh : Real.exp (3*h) < (2:ℝ)^63*p^2) :
    h < 2/3*Real.log p + 21*Real.log 2 := by
  have hL := Real.log_lt_log (Real.exp_pos _) hh
  rw [Real.log_exp, Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow] at hL
  norm_num at hL
  linarith

end CP402ProofCutoff

#print axioms CP402ProofCutoff.cubicVolume
#print axioms CP402ProofCutoff.cubicCoefficient
#print axioms CP402ProofCutoff.quadraticRawHeight
#print axioms CP402ProofCutoff.cubicRawHeight
#print axioms CP402ProofCutoff.cubicRawNorm
#print axioms CP402ProofCutoff.quadraticCap
#print axioms CP402ProofCutoff.cubicCap
#print axioms CP402ProofCutoff.quadraticLogGate
#print axioms CP402ProofCutoff.cubicLogGate
#print axioms CP402ProofCutoff.quadraticLogHeight
#print axioms CP402ProofCutoff.cubicLogHeight
