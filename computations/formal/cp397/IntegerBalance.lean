import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CP397Balance

theorem adjacent_nonnegative (a q : ℤ) : 0 ≤ (a-q)*(a-q-1) := by
  by_cases h : a ≤ q
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact mul_nonneg (by omega) (by omega)

theorem integer_balance_decreases (a b : ℤ) (h : b+2 ≤ a) :
    (a-1)^2+(b+1)^2 < a^2+b^2 := by nlinarith

theorem integer_balanced_lower {ι : Type*} (s : Finset ι) (f : ι → ℤ)
    (q r : ℤ) (hs : (∑ i ∈ s, f i) = (s.card : ℤ)*q+r) :
    (s.card-r)*q^2+r*(q+1)^2 ≤ ∑ i ∈ s, (f i)^2 := by
  calc
    (s.card-r)*q^2+r*(q+1)^2 =
        (2*q+1)*((s.card : ℤ)*q+r)-(s.card : ℤ)*(q*(q+1)) := by ring
    _ = ∑ i ∈ s, ((2*q+1)*f i-q*(q+1)) := by
      rw [← hs, Finset.sum_sub_distrib, ← Finset.mul_sum]
      simp [mul_comm]
    _ ≤ _ := Finset.sum_le_sum fun i _ => by
      nlinarith [adjacent_nonnegative (f i) q]

theorem residue_excess_identity (m q r : ℤ) :
    m*((m-r)*q^2+r*(q+1)^2)-(m*q+r)^2=r*(m-r) := by ring

#print axioms adjacent_nonnegative
#print axioms integer_balance_decreases
#print axioms integer_balanced_lower
#print axioms residue_excess_identity

end CP397Balance
