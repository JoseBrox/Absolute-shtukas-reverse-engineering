import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic

/-! Arithmetic certificates for the scoped CP402 condition-255 comparison.
This file does not formalize CRT enumeration, Minkowski's theorem,
the actual number-field atlas, or the statement or proof of condition 255. -/

namespace CP402Cutoff

def factorialBranch (n q t : ℕ) : ℕ :=
  2 * (t + 1) * (2 * (n + 1).factorial * q ^ (n + 2)) + 1

theorem factorial_branch (t : ℕ) :
    factorialBranch 3 4 t = 98304 * (t + 1) + 1 := by
  norm_num [factorialBranch, Nat.factorial]
  ring

theorem interval_positions (X M u0 H i : ℕ)
    (hl : X ≤ u0) (hh : u0 < X+M) (hi : i < H) :
    X ≤ u0 + M*i ∧ u0 + M*i < X + M*H := by
  have hm := Nat.mul_le_mul_left M (show i+1 ≤ H by omega)
  rw [Nat.mul_add, Nat.mul_one] at hm
  omega

theorem finite_count_error {X M H : ℝ} (hX : 0 ≤ X) (hM : 0 ≤ M) (hH : 0 ≤ H)
    (hs : 1296*M ≤ H) (hw : 1296*(X+1) ≤ H^2) :
    3*H*(5/18) + (3/2) * √(2*X+2*M*H+1) ≤ 11*H/12 := by
  have hp := mul_le_mul_of_nonneg_right hs hH
  have hz : 0 ≤ 2*X+2*M*H+1 := by positivity
  have heq := Real.sq_sqrt hz
  have hb : √(2*X+2*M*H+1) ≤ H/18 := by
    by_contra! hf
    have hlt := mul_self_lt_mul_self (show 0 ≤ H/18 by positivity) hf
    nlinarith
  linarith

theorem cap_integer_comparison {u C : ℕ} (hU : 0 < u) (hC : C ≤ u) :
    C * (2*u*(u+1)) < 2*(u*(u+1)*(2*u+1))^2 := by
  have hL : 1 < (u+1)*(2*u+1)^2 := by
    have hpp : 0 < (2*u+1)^2 := by positivity
    have hp : 1 ≤ (2*u+1)^2 := by omega
    calc
      1 < u+1 := by omega
      _ = (u+1)*1 := by ring
      _ ≤ (u+1)*(2*u+1)^2 := Nat.mul_le_mul_left _ hp
  have hD : C < u*((u+1)*(2*u+1)^2) := calc
    C ≤ u := hC
    _ = u*1 := by ring
    _ < u*((u+1)*(2*u+1)^2) := Nat.mul_lt_mul_of_pos_left hL hU
  have hprod : 0 < 2*u*(u+1) := by positivity
  calc
    C * (2*u*(u+1)) < (u*((u+1)*(2*u+1)^2))*(2*u*(u+1)) :=
      Nat.mul_lt_mul_of_pos_right hD hprod
    _ = 2*(u*(u+1)*(2*u+1))^2 := by ring

theorem survivors (H bad : ℕ) (hb : (bad : ℝ) ≤ 11 * H / 12) :
    H ≤ 12*(H-bad) := by
  have hh : (12 : ℝ) * bad ≤ 11 * H := by linarith
  have hn : 12*bad ≤ 11*H := by exact_mod_cast hh
  omega

theorem volume_inequality : 21^3*64*400 < (2:ℕ)^28 := by norm_num
theorem coefficient_box_inequality : 3*32*2^29 < (7:ℕ)*2^33 := by norm_num
theorem cubic_branch : (2:ℚ)*(20/29)*(22/31)<1 := by norm_num

end CP402Cutoff

#print axioms CP402Cutoff.factorial_branch
#print axioms CP402Cutoff.interval_positions
#print axioms CP402Cutoff.finite_count_error
#print axioms CP402Cutoff.cap_integer_comparison
#print axioms CP402Cutoff.survivors
#print axioms CP402Cutoff.volume_inequality
#print axioms CP402Cutoff.coefficient_box_inequality
#print axioms CP402Cutoff.cubic_branch
