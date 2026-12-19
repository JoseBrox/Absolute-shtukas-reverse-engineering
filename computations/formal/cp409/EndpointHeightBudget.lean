import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic
namespace CP409

theorem logarithmic_width (t : ℕ) {p c W : ℝ}
    (hc : 0 < c) (hW : 0 < W) (hp : 0 < p) (hwidth : c^t ≤ W^t*p) :
    (t:ℝ)*Real.log c ≤ (t:ℝ)*Real.log W + Real.log p := by
  have hh := Real.log_le_log (show 0 < c^t by positivity) hwidth
  rw [Real.log_mul (by positivity : W^t ≠ 0) (ne_of_gt hp)] at hh
  simpa only [Real.log_pow] using hh

theorem two_prime_log_budget (t : ℕ) (ht : 0 < t)
    {p q K v h R : ℝ} (hq : 0<q) (hK : 0<K)
    (hboost : (80*K^2)^t < q^2)
    (hvl : (t:ℝ)*Real.log v <
      (t:ℝ)*(Real.log (2*K*q)+Real.log p)+Real.log p)
    (hh : 3*h ≤ 2*Real.log v+Real.log 20)
    (hcap : 2*(Real.log p+Real.log q) ≤ 3*R) :
    ((t:ℝ)/((t:ℝ)+1))*h < R := by
  have htR : 0 < (t:ℝ) := by exact_mod_cast ht
  have hB := Real.log_lt_log (show 0 < (80*K^2)^t by positivity) hboost
  simp only [Real.log_pow, Nat.cast_ofNat] at hB
  have h80 : Real.log 80 = 2*Real.log 2 + Real.log 20 := by
    have hr : (80:ℝ) = 2^2*20 := by norm_num
    rw [hr, Real.log_mul (by norm_num) (by norm_num), Real.log_pow]
    norm_num
  have hL : 2*Real.log (2*K*q)+Real.log 20 =
      Real.log (80*K^2)+2*Real.log q := by
    rw [Real.log_mul (by positivity : 2*K≠0) (ne_of_gt hq),
        Real.log_mul (by norm_num : (2:ℝ)≠0) (ne_of_gt hK),
        Real.log_mul (by norm_num : (80:ℝ)≠0) (by positivity : K^2≠0), Real.log_pow,
        h80]
    norm_num
    ring
  have hhT := mul_le_mul_of_nonneg_left hh htR.le
  have hcT := mul_le_mul_of_nonneg_left hcap (show 0 ≤ (t:ℝ)+1 by positivity)
  have htH : 3*(t:ℝ)*h < 3*((t:ℝ)+1)*R := calc
    3*(t:ℝ)*h ≤ (t:ℝ)*(2*Real.log v+Real.log 20) := by nlinarith
    _ < 2*((t:ℝ)+1)*Real.log p+(t:ℝ)*(2*Real.log (2*K*q)+Real.log 20) := by
      nlinarith
    _ = 2*((t:ℝ)+1)*Real.log p+(t:ℝ)*(Real.log (80*K^2)+2*Real.log q) := by rw [hL]
    _ < 2*((t:ℝ)+1)*(Real.log p+Real.log q) := by nlinarith
    _ ≤ 3*((t:ℝ)+1)*R := by nlinarith
  rw [div_mul_eq_mul_div, div_lt_iff₀ (show 0 < (t:ℝ)+1 by positivity)]
  nlinarith

/-- K = 3367 * N(J₀) / c in CP409. Geometry and source hypotheses are not proved here. -/
theorem endpoint_height_budget (t : ℕ) (ht : 0<t)
    {p q c W K v h R : ℝ}
    (hp : 0<p) (hq : 0<q) (hc : 0<c) (hW : 0<W)
    (hK : 0<K) (hv : 0<v)
    (hwidth : c^t ≤ W^t*p)
    (hboost : (80*K^2)^t < q^2)
    (hvbound : v < (2*K*q*p*c)/W)
    (hheight : Real.exp (3*h) ≤ 20*v^2)
    (hcap : 2*(Real.log p+Real.log q) ≤ 3*R) :
    ((t:ℝ)/((t:ℝ)+1))*h < R := by
  have htR : 0 < (t:ℝ) := by exact_mod_cast ht
  have hw := logarithmic_width t hc hW hp hwidth
  have hvLog := Real.log_lt_log hv hvbound
  rw [Real.log_div (by positivity : 2*K*q*p*c≠0) (ne_of_gt hW),
      Real.log_mul (by positivity : 2*K*q*p≠0) (ne_of_gt hc),
      Real.log_mul (by positivity : 2*K*q≠0) (ne_of_gt hp)] at hvLog
  have hvT := mul_lt_mul_of_pos_left hvLog htR
  have hvL : (t:ℝ)*Real.log v <
      (t:ℝ)*(Real.log (2*K*q)+Real.log p)+Real.log p := by nlinarith
  have hh := Real.log_le_log (Real.exp_pos _) hheight
  rw [Real.log_exp, Real.log_mul (by norm_num : (20:ℝ)≠0) (by positivity : v^2≠0)] at hh
  simp only [Real.log_pow,Nat.cast_ofNat] at hh
  exact two_prime_log_budget t ht hq hK hboost hvL (by linarith) hcap
end CP409
#print axioms CP409.logarithmic_width
#print axioms CP409.two_prime_log_budget
#print axioms CP409.endpoint_height_budget
